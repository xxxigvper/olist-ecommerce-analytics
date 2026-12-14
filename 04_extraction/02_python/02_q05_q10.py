"""Run from the repository root. Keep order records and seller keys in memory."""
import io
import os
from pathlib import Path
import shutil
import subprocess

import numpy as np
import pandas as pd


def extract(name):
    sql = Path('04_extraction/01_sql', name + '.sql').read_text()
    cmd = [os.getenv('MYSQL') or shutil.which('mysql') or '/usr/local/mysql/bin/mysql',
           '--login-path=' + os.getenv('MYSQL_LOGIN_PATH', 'chatgpt'),
           '--protocol=TCP', '-h127.0.0.1', '-B', '-D', 'olist_ecommerce']
    table = subprocess.run(cmd, input=sql, text=True, capture_output=True, check=True)
    return pd.read_csv(io.StringIO(table.stdout), sep='\t', na_values=['NULL'])


def export(name, frame):
    outputs[name] = frame.reset_index(drop=True)


def wilson(p, n):
    z = 1.959964
    center = p + z*z/(2*n)
    radius = z*np.sqrt((p*(1-p)+z*z/(4*n))/n)
    return (center-radius)/(1+z*z/n), (center+radius)/(1+z*z/n)


def percentiles(x):
    return {f'p{k}': x.quantile(k/100) for k in (25, 50, 75, 90, 95)}


def same_money(x, y):
    assert round(x*100) == round(y*100), (x, y)


outputs = {}
monthly = pd.read_csv('04_extraction/03_exports/01_monthly.csv')
orders = monthly.total_orders.sum()
sales = monthly.total_revenue.sum()

# Q5. Binary RFM rules preserve the mass of buyers tied at one occasion.
b = extract('05_rfm')
same_money(b.revenue.sum(), sales)
cut = b.revenue.quantile(.75)
b['recency'] = np.where(b.recency_days <= 90, 'Recent', 'Older')
b['frequency'] = np.where(b.visits > 1, 'Repeat', 'One date')
b['monetary'] = np.where(b.revenue >= cut, 'High', 'Standard')
rfm = b.groupby(['recency', 'frequency', 'monetary'], as_index=False).agg(
    buyers=('visits','size'), revenue=('revenue','sum'), median_spend=('revenue','median'))
assert rfm.buyers.sum() == len(b) and len(rfm) == 8
same_money(rfm.revenue.sum(), sales)
rfm['buyer_pct'] = 100*rfm.buyers/len(b)
rfm['sales_pct'] = 100*rfm.revenue/sales
rfm['high_cutoff'] = cut
export('05_rfm', rfm.sort_values('revenue', ascending=False))

# Q6. One global fence for comparability across routes. Retain the tail.
d = extract('06_delivery')
assert len(d) == orders and d.days.dropna().ge(0).all()
valid = d.dropna(subset=['days','late','promised']).copy()
p = percentiles(valid.days)
fence = p['p75'] + 1.5*(p['p75']-p['p25'])
rows = []
for route, g in [('All',valid), *valid.groupby('route')]:
    tail = g.days > fence
    rows.append(dict(route=route, orders=len(g), late=int(g.late.sum()),
                     late_pct=100*g.late.mean(), **percentiles(g.days),
                     median_promise=g.promised.median(), upper_fence=fence,
                     above_fence=tail.sum(), late_above_fence=int(g.loc[tail,'late'].sum())))
assert sum(r['orders'] for r in rows[1:]) == len(valid)
export('06_delivery', pd.DataFrame(rows))
valid['promise'] = pd.cut(valid.promised, [-np.inf,14,21,28,np.inf],
                          labels=['<=14','15-21','22-28','29+'])
routes = valid[valid.route != 'Multi-seller']
cross = routes.groupby(['promise','route'], observed=True).late.agg(['size','sum','mean']).reset_index()
cross.columns = ['promise','route','orders','late','rate']
assert cross.orders.sum() == len(routes)
assert cross.late.sum() == routes.late.sum()
cross['late_pct'] = 100*cross.pop('rate')
export('06_promises', cross)

# Q7. Response timing sensitivity and a Newcombe interval for the risk difference.
a = extract('07_reviews')
assert len(a) == orders and a.delay_days.notna().sum() == len(valid)
same_money(a.revenue.sum(), sales)
v = a.dropna(subset=['score','delay_days']).copy()
v['timing'] = pd.cut(v.delay_days, [-np.inf,0,3,7,np.inf],
                     labels=['On time','1-3 days','4-7 days','8+ days'])
rows, differences = [], []
for scope, g in [('All responses',v),('After delivery',v[v.after_delivery.eq(1)])]:
    groups = list(g.groupby('timing',observed=True))
    assert sum(len(x) for _,x in groups) == len(g)
    for k, x in groups:
        low = x.score <= 2
        l,u = wilson(low.mean(),len(x))
        rows.append(dict(scope=scope, timing=k, reviews=len(x), low_count=low.sum(),
                         avg_score=x.score.mean(), low_pct=100*low.mean(),
                         lower_pct=l*100, upper_pct=u*100))
    base, late = [x.score.le(2) for _,x in g.groupby(g.delay_days.gt(0))]
    p0,p1 = base.mean(), late.mean()
    l0,u0 = wilson(p0,len(base))
    l1,u1 = wilson(p1,len(late))
    gap = p1-p0
    differences.append(dict(scope=scope, reviews=len(g), on_time_pct=p0*100, late_pct=p1*100,
                            gap_pp=100*gap, lower_pp=100*(gap-np.hypot(p1-l1,u0-p0)),
                            upper_pp=100*(gap+np.hypot(u1-p1,p0-l0)),
                            spearman=g.delay_days.rank().corr(g.score.rank())))
export('07_reviews',pd.DataFrame(rows))
export('07_gap',pd.DataFrame(differences))

# Q8. Ceiling for the top x%, exact first crossing for the revenue target.
s = extract('08_sellers')
same_money(s.revenue.sum(), sales)
assert s.seller.is_unique and np.allclose(s.revenue.cumsum(),s.cumulative,rtol=0,atol=.005)
s['sales_pct'] = 100*s.cumulative/sales
s['seller_pct'] = 100*s.position_no/len(s)
boundary = int(s.loc[s.sales_pct >= 80,'position_no'].min())
keep = set(np.ceil(len(s)*np.arange(1,101)/100).astype(int)) | {1,10,boundary-1,boundary}
export('08_concentration',s.loc[s.position_no.isin(keep),
                               ['position_no','seller_pct','cumulative','sales_pct']])

# Q9. Both axes use the same single-seller universe. Exclude missing scores from rates.
single = a.dropna(subset=['seller']).copy()
single['low'] = single.score.le(2)
single['late'] = single.delay_days.gt(0).where(single.delay_days.notna()).astype(float)
t = single.groupby('seller').agg(orders=('score','size'), reviews=('score','count'),
    revenue=('revenue','sum'), low_count=('low','sum'), measured=('late','count'),
    late=('late','sum')).join(s.set_index('seller').position_no)
assert t.position_no.notna().all() and t.orders.sum() == len(single)
exposure = extract('09_attribution').set_index('seller').reindex(s.seller)
assert np.allclose((exposure.single_sales + exposure.shared_sales).values, s.revenue, rtol=0, atol=.005)
assert np.allclose(exposure.single_sales.loc[t.index], t.revenue, rtol=0, atol=.005)
t['attributed_pct'] = 100*t.revenue/(t.revenue + exposure.shared_sales)
eligible = t[t.reviews >= 50].copy()
threshold = eligible.revenue.quantile(.75)
benchmark = eligible.low_count.sum()/eligible.reviews.sum()
eligible['low_pct'] = 100*eligible.low_count/eligible.reviews
eligible['late_pct'] = 100*eligible.late/eligible.measured
eligible['lower_pct'] = 100*wilson(eligible.low_pct/100,eligible.reviews)[0]
eligible['sales_band'] = np.where(eligible.revenue >= threshold,'High','Other')
eligible['risk'] = np.where(eligible.lower_pct > 100*benchmark,'Flagged','Unflagged')
matrix = eligible.groupby(['sales_band','risk'],as_index=False).agg(
    sellers=('orders','size'),orders=('orders','sum'),revenue=('revenue','sum'),
    reviews=('reviews','sum'),low_count=('low_count','sum'),late=('late','sum'),measured=('measured','sum'))
matrix['low_pct'] = 100*matrix.low_count/matrix.reviews
matrix['late_pct'] = 100*matrix.late/matrix.measured
matrix['sales_cutoff'] = threshold
matrix['benchmark_pct'] = 100*benchmark
assert matrix.sellers.sum() == len(eligible)
assert matrix.orders.sum() == eligible.orders.sum()
same_money(matrix.revenue.sum(), eligible.revenue.sum())
# Keep sales and the original seller cohort fixed for the response-time sensitivity.
post = single[single.after_delivery.eq(1)].groupby('seller').low.agg(['sum','size'])
eligible['post_n'] = post['size'].reindex(eligible.index, fill_value=0)
eligible['post_low'] = post['sum'].reindex(eligible.index, fill_value=0)
post_benchmark = eligible.post_low.sum()/eligible.post_n.sum()
post_lower = wilson(eligible.post_low/eligible.post_n, eligible.post_n)[0]
eligible['post_screen'] = np.select(
    [eligible.post_n < 50, post_lower > post_benchmark],
    ['Insufficient', 'Flagged'], default='Unflagged')
matrix['post_benchmark_pct'] = 100*post_benchmark
export('09_matrix',matrix)
export('09_seller_screen',eligible.sort_values('position_no').rename(columns={'position_no':'sales_rank_q8'}))

# Q10. Keep exclusions explicit and compare the same value definition across schedules.
pay = extract('10_installments')
assert len(pay) == orders
same_money(pay.revenue.sum(),sales)
card = pay[pay.scope=='Single credit card'].copy()
card['band'] = pd.cut(card.terms,[0,1,3,6,12,np.inf],labels=['1','2-3','4-6','7-12','13+'])
pay.loc[card.index,'scope'] = card.band.astype(str) + ' payment(s)'
rows = []
for k,g in pay.groupby('scope',sort=False):
    rows.append(dict(scope=k, orders=len(g), revenue=g.revenue.sum(),
                     aov=g.revenue.mean(), **percentiles(g.revenue)))
assert sum(r['orders'] for r in rows) == orders and card.band.notna().all()
schedules = pd.DataFrame(rows).set_index('scope')
labels = [label + ' payment(s)' for label in card.band.cat.categories]
schedule_order = labels + sorted(set(schedules.index)-set(labels))
schedules = schedules.loc[schedule_order].reset_index()
schedules['scope'] = schedules.scope.str.replace(' payment(s)', ' installments', regex=False)
schedules.loc[0, 'scope'] = '1 payment'
same_money(schedules.revenue.sum(),sales)
export('10_installments', schedules)
card['plan'] = np.where(card.terms.eq(1),'once','split')
bycat = card.groupby(['category','plan']).revenue.agg(['size','median']).unstack()
bycat.columns = ['_'.join(k) for k in bycat.columns]
bycat = bycat.dropna().query('size_once >= 100 and size_split >= 100').copy()
bycat['gap_brl'] = bycat.median_split-bycat.median_once
comparison = card.groupby('plan').revenue.agg(['size','median','mean']).reset_index()
export('10_comparison',comparison)
export('10_category_check',bycat.reset_index().sort_values('gap_brl',ascending=False))

for name, frame in outputs.items():
    assert 'seller' not in frame.columns and not frame.isna().any().any()
    for col in ['late','measured','size_once','size_split']:
        if col in frame:
            frame[col] = frame[col].astype(int)
    frame.to_csv(Path('04_extraction/03_exports',name+'.csv'), index=False, float_format='%.4f')
