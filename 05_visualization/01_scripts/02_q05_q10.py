"""Regenerate six figures using the published aggregate CSVs."""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import PercentFormatter
from matplotlib.patches import FancyBboxPatch

NAVY, BLUE, TEAL, RED, MUTED = '#152f48','#3264a3','#007562','#b54426','#526779'
plt.rcParams.update({'font.size':12, 'text.color':NAVY, 'axes.labelcolor':MUTED,
                     'xtick.color':MUTED,'ytick.color':NAVY,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.spines.left':False,
                     'axes.spines.bottom':False,'xtick.major.size':0,'ytick.major.size':0})


def read(name):
    return pd.read_csv(Path('04_extraction/03_exports',name+'.csv'))


def canvas(title, sub, left=.21, height=5.6):
    fig = plt.figure(figsize=(11,height), facecolor='white')
    fig.text(.045,.91,title,fontsize=19,weight='bold')
    fig.text(.045,.843,sub,color=MUTED,fontsize=12)
    ax = fig.add_axes([left,.16,.94-left,.59])
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#dee7ee')
    return fig,ax


def finish(fig, name, note):
    fig.text(.045,.042,note,color=MUTED,fontsize=10.5)
    fig.savefig('05_visualization/02_charts/'+name+'.png',dpi=160)
    plt.close(fig)


def rfm():
    x = read('05_rfm')
    fig,ax = canvas('Which buyers account for product sales?',
                    'Share of revenue by purchase recency, frequency and cumulative spend',.30,6)
    y = np.arange(len(x))
    ax.barh(y,x.sales_pct,color=np.where(x.monetary.eq('High'),TEAL,BLUE),height=.58)
    ax.set_yticks(y, x.recency+'  /  '+x.frequency+'  /  '+x.monetary,fontsize=11)
    for i,r in x.iterrows():
        ax.text(r.sales_pct+.65,i,f'{r.sales_pct:.2f}%',va='center',fontsize=11)
    ax.set_xlim(0,56)
    ax.xaxis.set_major_formatter(PercentFormatter(100,0))
    ax.invert_yaxis()
    finish(fig,'05_rfm',f'Recent = last 90 days. Repeat = multiple purchase dates. Green = spend at or above P75 (R${x.high_cutoff.iloc[0]:.2f}).')


def delivery():
    x = read('06_delivery').set_index('route').loc[['Same state','Interstate','Multi-seller','All']]
    fig,ax = canvas('How long does delivery take?',
                    'Elapsed days from purchase to receipt   /   Box spans P25–P75, line ends at P95')
    for i,r in enumerate(x.itertuples()):
        color = RED if i==1 else BLUE
        ax.hlines(i,r.p25,r.p95,color,lw=2)
        ax.hlines(i,r.p25,r.p75,color,lw=16,alpha=.26)
        ax.scatter([r.p50,r.p95],[i,i],color=color,s=[75,40])
        ax.text(r.p50,i-.19,f'{r.p50:.1f}',ha='center',color=color,weight='bold')
        ax.text(r.p95+.55,i,f'{r.p95:.1f}',va='center',color=color)
    ax.set_yticks(range(4),x.index)
    ax.set(xlim=(0,37),ylim=(3.45,-.65))
    finish(fig,'06_delivery','Labels show the median and P95 in days. Multi-seller orders form a separate group. The last row combines all routes.')


def reviews():
    x = read('07_reviews')
    fig,ax = canvas('How do low ratings vary with delivery delays?',
                    'Share of reviews rated 1–2 stars by days past the promised date   /   95% Wilson intervals')
    for i,(key,g) in enumerate(x.groupby('scope',sort=False)):
        y = np.arange(len(g)) + (i-.5)*.31
        color = [RED,TEAL][i]
        ax.errorbar(g.low_pct,y,xerr=[g.low_pct-g.lower_pct,g.upper_pct-g.low_pct],
                    fmt='o',capsize=4,color=color,label=key,ms=8)
        for j,r in zip(y,g.itertuples()):
            ax.text(r.upper_pct+1.6,j,f'{r.low_pct:.1f}%',va='center',color=color,fontsize=11)
    ax.set_yticks(np.arange(4),x.timing.unique())
    ax.set(xlim=(0,92),ylim=(3.5,-.55))
    ax.legend(loc='upper right',frameon=False,fontsize=11)
    ax.xaxis.set_major_formatter(PercentFormatter(100,0))
    last = x.loc[(x.scope=='After delivery') & (x.timing=='8+ days'),'reviews'].item()
    finish(fig,'07_reviews',f'The second series includes answers at or after receipt. Only {last:,} such reviews remain in the 8+ day group.')


def pareto():
    x = read('08_concentration')
    r = x[x.sales_pct>=80].iloc[0]
    fig,ax = canvas('How concentrated is seller revenue?',
                    'Cumulative share of product sales, starting with the highest-revenue seller',.11)
    ax.grid(axis='y',color='#dee7ee')
    ax.plot([0,100],[0,100],ls='--',color='#a2b3c2')
    ax.plot([0,*x.seller_pct],[0,*x.sales_pct],color=BLUE,lw=3)
    ax.plot([0,r.seller_pct,r.seller_pct],[r.sales_pct,r.sales_pct,0],ls=':',color=TEAL,lw=2)
    ax.scatter(r.seller_pct,r.sales_pct,color=TEAL,s=90,zorder=4)
    ax.text(r.seller_pct+3,72,f'{r.position_no:,.0f} sellers  ·  {r.sales_pct:.2f}% of sales',color=TEAL,weight='bold')
    ax.text(66,52,'Equal shares',color=MUTED,rotation=18)
    ax.set(xlim=(0,100),ylim=(0,104))
    for axis in (ax.xaxis,ax.yaxis):
        axis.set_major_formatter(PercentFormatter(100,0))
    finish(fig,'08_concentration','Horizontal axis = cumulative share of sellers. The dotted line marks the first seller rank to reach 80% of revenue.')


def matrix():
    x = read('09_matrix')
    fig,ax = canvas('Which sellers merit a closer review?',
                    f'Single-seller orders   /   At least 50 reviews   /   High sales start at R${x.sales_cutoff.iloc[0]:,.2f}',.05)
    ax.set(xlim=(0,1),ylim=(0,1))
    ax.axis('off')
    for i,tag in enumerate(['Unflagged','Flagged']):
        ax.text(.368+i*.421,.965,tag,ha='center',weight='bold')
        for j,band in enumerate(['High','Other']):
            r = x[(x.risk==tag)&(x.sales_band==band)].iloc[0]
            y = .69-j*.44
            left = .17+i*.421
            if i==0:
                ax.text(.145,y,band+' sales',ha='right',va='center')
            color = RED if i else TEAL
            ax.add_patch(FancyBboxPatch((left,y-.187),.396,.374,boxstyle='round,pad=.007,rounding_size=.014',
                                        facecolor=color,alpha=.23 if i==1 and j==0 else .13,edgecolor='none'))
            ax.text(left+.022,y+.035,f'{r.sellers} sellers',color=color,weight='bold',fontsize=16)
            ax.text(left+.022,y-.091,f'R${r.revenue/1e6:.2f}M    /    {r.low_pct:.1f}% low scores',fontsize=11)
    finish(fig,'09_matrix',f'Flagged = lower end of the 95% Wilson interval for 1–2 stars exceeds the pooled rate of {x.benchmark_pct.iloc[0]:.2f}%.')


def plans():
    x = read('10_installments').iloc[:5]
    fig,ax = canvas('How large are baskets on longer payment plans?',
                    'Product value in BRL   /   Dots show medians and bars span the middle 50% of orders',.25)
    for i,r in enumerate(x.itertuples()):
        color = TEAL if i<4 else MUTED
        ax.hlines(i,r.p25,r.p75,color=color,lw=11,alpha=.30)
        ax.scatter(r.p50,i,s=80,color=color)
        ax.text(r.p50,i-.19,f'R${r.p50:,.2f}',ha='center',color=color,weight='bold',fontsize=11)
    ax.set_yticks(range(len(x)),[f'{r.scope.split()[0]}×   ({r.orders:,} orders)' for r in x.itertuples()],fontsize=11)
    ax.set(xlim=(0,425),ylim=(4.5,-.7))
    finish(fig,'10_installments','Single credit-card payment records only. The 13+ group is small. Product value excludes freight.')


if __name__ == '__main__':
    for draw in (rfm,delivery,reviews,pareto,matrix,plans):
        draw()
