"""Rebuild and validate the 16 aggregate CSVs for Q1–Q10 from MySQL."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    # Q5–Q10 use the monthly totals from Q1 for reconciliation.
    for name in ('01_q01_q04.py', '02_q05_q10.py'):
        script = ROOT / '04_extraction' / '02_python' / name
        print(f'Running {name}', flush=True)
        subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)


if __name__ == '__main__':
    main()
