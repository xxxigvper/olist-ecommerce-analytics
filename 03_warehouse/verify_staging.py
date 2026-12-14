"""Read-only CSV to MySQL reconciliation. Run from the repository root."""
import csv
import os
import re
import shutil
import subprocess
from decimal import Decimal
from pathlib import Path

MYSQL = os.getenv("MYSQL") or shutil.which("mysql") or "/usr/local/mysql/bin/mysql"
CLEAN = Path(os.getenv("OLIST_CLEAN_DIR", "02_cleaning/processed"))
KEYS = {"order_items": 2, "reviews": 2, "payments": 2}


def normalize(value, kind):
    if value == "":
        return None
    if kind == "decimal":
        return str(Decimal(value).quantize(Decimal("0.01")))
    if kind == "int":
        return str(int(value))
    if kind == "datetime" and len(value) == 10:
        return value + " 00:00:00"
    return value


def verify(name, ddl):
    columns = dict(re.findall(r"`(\w+)` ([a-z]+)", ddl))
    width = KEYS.get(name, 1)
    expected = {}
    with (CLEAN / f"{name}_clean.csv").open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source)
        if next(reader) != list(columns):
            raise ValueError(f"{name}: header differs from staging DDL")
        for raw in reader:
            row = tuple(normalize(x, t) for x, t in zip(raw, columns.values(), strict=True))
            key = row[:width]
            if None in key or key in expected:
                raise ValueError(f"{name}: duplicate or incomplete source key")
            expected[key] = row

    # Hex encoding preserves tabs, newlines and backslashes inside review text.
    fields = ",".join(
        f"IFNULL(HEX(CAST(`{c}` AS CHAR CHARACTER SET utf8mb4)), 'NULL')" for c in columns
    )
    cmd = [MYSQL, "--login-path=" + os.getenv("MYSQL_LOGIN_PATH", "chatgpt"),
           "--protocol=TCP", "-h127.0.0.1", "-BN", "-D", "olist_ecommerce",
           "-e", f"SELECT {fields} FROM stg_{name}"]
    result = subprocess.check_output(cmd, text=True)
    count = len(expected)
    extra = changed = 0
    for line in result.splitlines():
        row = tuple(None if x == "NULL" else bytes.fromhex(x).decode("utf-8")
                    for x in line.split("\t"))
        ref = expected.pop(row[:width], None)
        if ref is None:
            extra += 1
        elif ref != row:
            changed += 1
    print(f"{name}: source={count} missing={len(expected)} extra={extra} changed={changed}")
    return not (expected or extra or changed)


if __name__ == "__main__":
    ddl = Path(__file__).with_name("01_staging.sql").read_text()
    tables = re.findall(r"CREATE TABLE stg_(\w+) \((.*?)\) DEFAULT", ddl, re.S)
    if len(tables) != 7:
        raise SystemExit("Expected seven staging tables in 01_staging.sql")
    checks = [verify(name, body) for name, body in tables]
    if not all(checks):
        raise SystemExit("Resolve staging differences before rebuilding the warehouse.")
