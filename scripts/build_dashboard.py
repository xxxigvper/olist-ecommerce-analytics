"""Refresh the offline dashboard in place from published aggregates."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
page = root / 'dashboard/index.html'
payload = {}
for name in ('01_monthly', '02_category', '03_state', '04_repeat', '05_rfm',
             '06_delivery', '07_reviews', '08_concentration', '09_matrix', '10_installments'):
    with (root / 'data' / (name + '.csv')).open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError(name)
    payload[name] = rows

html = page.read_text(encoding='utf-8')
start = '<script type="application/json" id="snapshot">'
head, rest = html.split(start)
_, tail = rest.split('</script>', 1)
data = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
page.write_text(head + start + data + '</script>' + tail, encoding='utf-8')
