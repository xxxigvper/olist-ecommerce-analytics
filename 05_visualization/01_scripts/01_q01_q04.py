"""Generate accessible SVGs from aggregate query results using the standard library."""
from html import escape
from pathlib import Path
from xml.etree import ElementTree
from statistics import median

INK, BLUE, GREEN, RED, GRAY = '#152f48', '#3264a3', '#007562', '#b54426', '#526779'


class Chart:
    def __init__(self, title, subtitle, height=440):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" width="960" height="{height}">',
            f'<title>{escape(title)}</title><desc>{escape(subtitle)}</desc>',
            '<rect width="100%" height="100%" rx="14" fill="#f5f8fa"/>',
            '<g font-family="Arial, sans-serif">'
        ]
        self.label(34, 44, title, 26, bold=True)
        self.label(34, 76, subtitle, 17, GRAY)

    def label(self, x, y, text, size=16, color=INK, anchor='start', bold=False):
        self.parts.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
                          f'font-size="{size}" font-weight="{700 if bold else 400}">{escape(str(text))}</text>')

    def line(self, points, color='#d1dce4', width=1):
        coords = ' '.join(f'{x:.1f},{y:.1f}' for x, y in points)
        self.parts.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="{width}"/>')

    def dot(self, x, y, color, radius=5, title=''):
        self.parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="{color}"><title>{escape(title)}</title></circle>')

    def save(self, name):
        svg = '\n'.join(self.parts + ['</g></svg>'])
        ElementTree.fromstring(svg)
        Path('05_visualization/02_charts', name + '.svg').write_text(svg + '\n')


def trend(months):
    rows = [m for m in months if '2017-01' <= m['month_start'] < '2018-08']
    c = Chart('Monthly product revenue and GMV', 'January 2017 – July 2018    /    R$ millions    /    The gap between the lines represents freight.')
    x = lambda i: 85 + i * 44
    y = lambda v: 382 - v / 4800
    for i in range(5):
        h = y(i * 300000)
        c.line([(85,h),(877,h)])
        c.label(68,h+5,f'{i*.3:.1f}',anchor='end')
    for i in range(0,19,3):
        stamp = rows[i]['month_start']
        month = ['Jan','Apr','Jul','Oct'][int(stamp[5:7])//3]
        c.label(x(i),410,month+' '+stamp[2:4],anchor='middle')
    for key, color, name, offset in [('total_gmv',BLUE,'GMV',-6),('total_revenue',GREEN,'Sales',10)]:
        pts = [(x(i),y(float(r[key]))) for i,r in enumerate(rows)]
        c.line(pts,color,3)
        for i,(a,b) in enumerate(pts):
            c.dot(a,b,color,4,rows[i]['month_start']+'  R$'+rows[i][key])
        c.label(889,pts[-1][1]+offset,name,16,color,bold=True)
    c.label(x(10),120,'Nov 2017',16,INK,'middle',True)
    c.save('01_sales')


def pareto(cats):
    c = Chart('How many categories account for 80% of sales?',
              'Cumulative share of product revenue    /    September 2016 – August 2018')
    x = lambda rank: 82 + rank*820/len(cats)
    y = lambda pct: 380 - 2.55*pct
    for pct in range(0,101,20):
        c.line([(82,y(pct)),(902,y(pct))],RED if pct==80 else '#d1dce4')
        c.label(70,y(pct)+5,f'{pct}%',anchor='end')
    pts = [(82,380)] + [(x(i), y(float(r['cumulative_pct']))) for i,r in enumerate(cats,1)]
    cut = next(i for i,r in enumerate(cats,1) if float(r['cumulative_pct'])>=80)
    c.line(pts[:cut+1],GREEN,4)
    c.line(pts[cut:],BLUE,3)
    for i in (5,10,cut):
        a,b = pts[i]
        c.dot(a,b,GREEN,6)
        c.label(a+15,b+25,cats[i-1]['cumulative_pct']+'%',17,GREEN,bold=True)
    for i in (0,5,10,cut,30,45,60,len(cats)):
        c.label(x(i),404,i,15,anchor='middle')
    c.label(490,429,'Categories ranked by revenue',15,GRAY,'middle')
    c.save('02_categories')


def matrix(cats):
    rows = [r for r in cats if int(r['orders_h1_17'])>=100 and r['category']!='unknown']
    split = median(float(r['revenue_h1_18']) for r in rows)
    growth = 100*(sum(float(r['revenue_h1_18']) for r in cats)/sum(float(r['revenue_h1_17']) for r in cats)-1)
    c = Chart('Category size and growth',f'H1 2018 sales in R$ thousands   /   {len(rows)} named categories with at least 100 orders in H1 2017',510)
    x = lambda v: 85+v*1.36
    y = lambda v: 416-v/2000
    for k in [0,100,200,300,400,500,600]:
        c.line([(85,y(k*1000)),(901,y(k*1000))])
        c.label(66,y(k*1000)+5,k,15,GRAY,'end')
        c.label(x(k),439,str(k)+'%',15,GRAY,'middle')
    c.line([(x(growth),143),(x(growth),416)],GRAY,1.5)
    c.line([(85,y(split)),(901,y(split))],GRAY,1.5)
    c.label(x(growth)+95,106,f'Olist growth +{growth:.1f}%',15)
    c.label(900,y(split)-8,f'Median sales R${split/1000:.0f}k',15,anchor='end')
    labels={'baby':('Baby',0,-14),'watches_gifts':('Watches & Gifts',74,5),
            'health_beauty':('Health & Beauty',0,-11),'cool_stuff':('Cool Stuff',0,-14),
            'furniture_decor':('Furniture & Decor',-82,-6),'electronics':('Electronics',60,0)}
    for r in rows:
        a,b=x(float(r['yoy_pct'])),y(float(r['revenue_h1_18']))
        color=GREEN if float(r['yoy_pct'])>=growth else BLUE
        c.dot(a,b,color,3.4,r['category']+'  '+r['yoy_pct']+'%')
        if r['category'] in labels:
            name,dx,dy=labels[r['category']]
            c.label(a+dx,b+dy,name,15,color,'middle',True)
    c.label(490,477,'Product revenue growth vs. H1 2017',16,GRAY,'middle')
    c.save('02_category_matrix')


def geography(states):
    c = Chart('Where did spending per buyer change?', 'Five largest contributors to sales growth    /    Average product spend per active buyer in BRL',455)
    x = lambda v: 238+(v-125)*19
    c.dot(250,115,BLUE)
    c.label(265,121,'H1 2017')
    c.dot(390,115,GREEN)
    c.label(405,121,'H1 2018')
    c.label(914,121,'Change',16,GRAY,'end')
    names={'SP':'São Paulo','MG':'Minas Gerais','RJ':'Rio de Janeiro','PR':'Paraná','RS':'Rio Grande do Sul'}
    for v in range(125,156,5):
        c.line([(x(v),145),(x(v),400)])
        c.label(x(v),426,v,15,GRAY,'middle')
    for i,r in enumerate(states[:5]):
        y=170+52*i
        a,b=[float(r['spend_'+t]) for t in ('17','18')]
        c.label(34,y+5,names.get(r['state_code'],r['state_code']),17)
        c.line([(x(a),y),(x(b),y)],INK,2)
        c.dot(x(a),y,BLUE,7)
        c.dot(x(b),y,GREEN,7)
        c.label(914,y+6,f'{b-a:+.2f}',18,GREEN if b>=a else RED,'end',True)
    c.save('03_spending')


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
    Path('05_visualization/02_charts/'+name+'.svg').write_text(doc)

if __name__ == '__main__':
    import csv

    def load(name):
        with Path('04_extraction/03_exports',name+'.csv').open(newline='', encoding='utf-8') as f:
            return list(csv.DictReader(f))

    months, cats, states, repeat = map(load, (
        '01_monthly', '02_category', '03_state', '04_repeat'))
    trend(months)
    pareto(cats)
    matrix(cats)
    geography(states)
    bars('03_states','Contribution to national revenue growth','Top five customer states  /  January–June 2018 vs. January–June 2017',[(l,float(r['growth_brl']),r['growth_share_pct']+'%') for l,r in zip(['São Paulo','Minas Gerais','Rio de Janeiro','Paraná','Rio Grande do Sul'],states)] if [r['state_code'] for r in states[:5]]==['SP','MG','RJ','PR','RS'] else [(r['state_code'],float(r['growth_brl']),r['growth_share_pct']+'%') for r in states[:5]])
    n=[int(r['repeat_buyers']) for r in repeat]
    bars('04_repeat','When did buyers return for the first time?',f'Each buyer appears once  /  Share of {n[-1]:,} buyers returning by day 90',[(label,v,f'{v:,} buyers   ·   {v/n[-1]:.1%}') for label,v in zip(['Days 1–30','Days 31–60','Days 61–90'],[n[0],n[1]-n[0],n[2]-n[1]])])
