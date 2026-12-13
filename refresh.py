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
    with open(P('data')/(file.stem+'.csv'),'w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([['' if x=='NULL' else x for x in row] for row in rows])
    return [dict(zip(rows[0],row)) for row in rows[1:]]
names = ['01_monthly', '02_category', '03_state', '04_cohorts', '04_repeat']
months, cats, states, cohorts, repeat = [export(P('sql') / (name + '.sql')) for name in names]
def total(rows,key):
    return sum(Decimal(r[key]) for r in rows)
assert total(months,'total_revenue')==total(cats,'total_revenue')
for y in ('17','18'):
    half=[r for r in months if r['month_start'][2:4]==y and int(r['month_start'][5:7])<=6]
    assert total(half,'total_revenue')==total(states,'revenue_'+y)
    assert total(half,'total_orders')==total(states,'orders_'+y)
running=0
for r,k in zip(repeat,['days_01_30','days_31_60','days_61_90']):
    running+=total(cohorts,k)
    assert running==int(r['repeat_buyers']) and total(cohorts,'buyers')==int(r['eligible_buyers'])
print('Reconciled sales, state totals and repeat buyers.')

def bars(name,title,subtitle,items):
    import xml.etree.ElementTree as ET
    from html import escape
    h=148+52*len(items)
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}"><title>{escape(title)}</title><rect width="960" height="{h}" fill="#f5f8fa"/><g font-family="Arial,sans-serif" fill="#153450">']
    def label(x,y,t,size=17,weight=400,anchor='start'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(t)}</text>')
    label(32,44,title,26,700)
    label(32,77,subtitle,17)
    peak=max(x[1] for x in items)
    for i,(title,v,disp) in enumerate(items):
        y=128+52*i
        label(32,y,title)
        color='#007868' if i==0 else '#386791'
        svg.append(f'<rect x="240" y="{y-19}" width="{v*476/peak:.2f}" height="24" rx="3" fill="{color}"/>')
        label(928,y,disp,18,700,'end')
    svg.append('</g></svg>')
    doc=''.join(svg)
    ET.fromstring(doc)
    P('images/'+name+'.svg').write_text(doc)
def money(v):
    return 'R$'+format(v,',.2f')
bars('sales','Highest monthly product revenue','Top five observed months  /  BRL excluding freight',[(r['month_start'][:7],float(r['total_revenue']),money(float(r['total_revenue']))) for r in sorted(months,key=lambda r:-float(r['total_revenue']))[:5]])
bars('categories','Leading categories by revenue','Share of product revenue across all categories',[(r['category'].replace('_',' ').title(),float(r['total_revenue']),r['revenue_contribution_pct']+'%') for r in cats[:5]])
bars('states','Contribution to national revenue growth','Top five customer states  /  January–June 2018 vs. January–June 2017',[(l,float(r['growth_brl']),r['growth_share_pct']+'%') for l,r in zip(['São Paulo','Minas Gerais','Rio de Janeiro','Paraná','Rio Grande do Sul'],states)] if [r['state_code'] for r in states[:5]]==['SP','MG','RJ','PR','RS'] else [(r['state_code'],float(r['growth_brl']),r['growth_share_pct']+'%') for r in states[:5]])
n=[int(r['repeat_buyers']) for r in repeat]
bars('repeat','When did buyers return for the first time?',f'Each buyer appears once  /  Share of {n[-1]:,} buyers returning by day 90',[(label,v,f'{v:,} buyers   ·   {v/n[-1]:.1%}') for label,v in zip(['Days 1–30','Days 31–60','Days 61–90'],[n[0],n[1]-n[0],n[2]-n[1]])])
