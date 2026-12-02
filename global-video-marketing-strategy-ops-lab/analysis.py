"""Reproduce regional monthly data, KPI aggregation, and trend forecast.
Run from the folder containing marketing_data.csv: python analysis.py.
All data are deterministic and synthetic."""
import csv, math, statistics
from collections import defaultdict
with open('marketing_data.csv', newline='') as f:
    rows=list(csv.DictReader(f))
for r in rows:
    for k in r:
        if k!='region': r[k]=int(r[k])
assert len(rows)==60 and len({(r['region'],r['month']) for r in rows})==60
for r in rows:
    assert 0<=r['retained_viewers']<=r['active_viewers']
    assert 0<=r['qualified_activations']<=r['acquired_viewers']
    assert 0<=r['creator_activated']<=r['creator_signups']
groups=defaultdict(list)
for r in rows: groups[r['region']].append(r)
for region,g in groups.items():
    g.sort(key=lambda r:r['month'])
    x=[r['month'] for r in g[:9]]
    y=[r['active_viewers'] for r in g[:9]]
    xm,ym=statistics.mean(x),statistics.mean(y)
    slope=sum((a-xm)*(b-ym) for a,b in zip(x,y))/sum((a-xm)**2 for a in x)
    intercept=ym-slope*xm
    pred=lambda m:intercept+slope*m
    mape=statistics.mean(abs(pred(r['month'])-r['active_viewers'])/r['active_viewers'] for r in g[9:])*100
    dec=g[-1]
    print(region, 'Dec retention',round(dec['retained_viewers']/dec['active_viewers'],4),
          'holdout MAPE',round(mape,2),'months 13–15',[round(pred(m)) for m in range(13,16)])
