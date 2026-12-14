"""Run from the repository root. Only aggregate results are exported."""
import csv, os, subprocess, pathlib, shutil
from decimal import Decimal
P = pathlib.Path
mysql = os.getenv('MYSQL') or shutil.which('mysql') or '/usr/local/mysql/bin/mysql'
def export(file):
    cmd = [mysql, '--login-path='+os.getenv('MYSQL_LOGIN_PATH','chatgpt'),
           '--protocol=TCP','-h127.0.0.1','-B','-D','olist_ecommerce']
    result = subprocess.run(cmd,input=file.read_text(),text=True,capture_output=True)
    if result.returncode:
        raise SystemExit(result.stderr)
    rows=list(csv.reader(result.stdout.splitlines(),delimiter='\t'))
    with open(P('04_extraction/03_exports')/(file.stem+'.csv'),'w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([['' if x=='NULL' else x for x in row] for row in rows])
    return [dict(zip(rows[0],row)) for row in rows[1:]]
names = ['01_monthly', '02_category', '03_state', '04_cohorts', '04_repeat']
months, cats, states, cohorts, repeat = [export(P('04_extraction/01_sql') / (name + '.sql')) for name in names]
def total(rows,key):
    return sum(Decimal(r[key]) for r in rows)
assert total(months,'total_revenue')==total(cats,'total_revenue')
for y in ('17','18'):
    half=[r for r in months if r['month_start'][2:4]==y and int(r['month_start'][5:7])<=6]
    assert total(half,'total_revenue') == total(cats,'revenue_h1_'+y)
    assert total(half,'total_revenue')==total(states,'revenue_'+y)
    assert total(half,'total_orders')==total(states,'orders_'+y)
assert total(months,'total_gmv') == total(cats,'total_gmv')
assert total(cats,'growth_brl') == total(states,'growth_brl')
assert all(len(set(row[key] for row in rows)) == len(rows)
           for rows,key in [(months,'month_start'),(cats,'category'),(states,'state_code')])
running=0
for r,k in zip(repeat,['days_01_30','days_31_60','days_61_90']):
    running+=total(cohorts,k)
    assert running==int(r['repeat_buyers']) and total(cohorts,'buyers')==int(r['eligible_buyers'])
print('Reconciled sales, state totals and repeat buyers.')
