"""Refresh the offline dashboard in place from published aggregates."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
page = root / '05_visualization/03_dashboard/index.html'
payload = {}
for name in ('01_monthly', '02_category', '03_state', '04_repeat', '05_rfm',
             '06_delivery', '07_reviews', '08_concentration', '09_matrix', '10_installments'):
    with (root / '04_extraction/03_exports' / (name + '.csv')).open(encoding='utf-8', newline='') as f:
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


def preview():
    """Render the full-history overview as a static preview for GitHub."""
    from datetime import datetime
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter
    from matplotlib.patches import FancyBboxPatch

    months = payload['01_monthly']
    categories = sorted(payload['02_category'], key=lambda r: float(r['total_revenue']), reverse=True)[:6]
    orders = sum(int(r['total_orders']) for r in months)
    sales = sum(float(r['total_revenue']) for r in months)
    gmv = sum(float(r['total_gmv']) for r in months)
    navy, teal, blue, gray = '#102f40', '#00786e', '#315ea4', '#496476'
    fig = plt.figure(figsize=(12, 6), facecolor='#f1f5f7')

    def box(x, y, w, h, color):
        fig.add_artist(FancyBboxPatch((x, y), w, h, transform=fig.transFigure,
                       boxstyle='round,pad=0.002,rounding_size=0.014',
                       facecolor=color, edgecolor='none', zorder=-1))

    def label(x, y, value, size, color=navy, weight='normal'):
        fig.text(x, y, value, fontsize=size, color=color, weight=weight)

    box(-.02, .835, 1.04, .2, navy)
    label(.028, .943, 'OLIST    /    BRAZIL                                      2016 – 2018', 10, '#8de1d0', 'bold')
    label(.028, .867, 'Marketplace performance', 23, 'white', 'bold')
    label(.624, .877, 'Overview     /     Customers     /     Operations', 12, 'white')
    for i, (key, value) in enumerate([
        ('Product sales', f'R${sales/1e6:.2f}M'), ('GMV incl. freight', f'R${gmv/1e6:.2f}M'),
        ('Delivered orders', f'{orders:,}'), ('Average order', f'R${sales/orders:.2f}')]):
        x = .025 + .241*i
        box(x, .64, .227, .163, teal if not i else 'white')
        label(x+.014, .751, key, 11, gray if i else 'white')
        label(x+.014, .671, value, 21, navy if i else 'white', 'bold')
    box(.025, .08, .516, .53, 'white')
    box(.555, .08, .420, .53, 'white')
    label(.045, .552, 'Monthly performance', 14, navy, 'bold')
    label(.577, .552, 'Leading categories by product sales', 13, navy, 'bold')
    ax = fig.add_axes([.078, .175, .434, .315])
    dates = [datetime.strptime(r['month_start'], '%Y-%m-%d') for r in months]
    for key, color, name in [('total_revenue', teal, 'Product sales'), ('total_gmv', blue, 'GMV')]:
        xs, ys = [], []
        for d, r in zip(dates, months):
            if xs and (d-xs[-1]).days > 32:
                xs.append(d)
                ys.append(float('nan'))
            xs.append(d)
            ys.append(float(r[key])/1e6)
        ax.plot(xs, ys, 'o-', lw=2.2, ms=4, color=color, label=name)
    ax.set_xticks(dates[::5], [d.strftime('%b %y') for d in dates[::5]])
    ax.set_ylim(bottom=0)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f'{x:g}M'))
    ax.legend(frameon=False, loc='upper left', fontsize=9)
    ax.grid(axis='y', color='#e2ebef')
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, colors=gray, labelsize=9, pad=6)
    for i, r in enumerate(categories):
        y = .475 - .066*i
        amount = float(r['total_revenue'])
        label(.577, y, r['category'].replace('_', ' ').capitalize(), 10)
        box(.724, y, .138*amount/float(categories[0]['total_revenue']), .018, teal)
        label(.874, y, f'R${amount/1e6:.2f}M', 10, navy, 'bold')
    label(.028, .028, 'Delivered orders  /  BRL     •     August 2018 is partial. Gaps indicate missing months.', 10, gray)
    fig.savefig(page.with_name('preview.png'), dpi=150)
    plt.close(fig)


preview()
