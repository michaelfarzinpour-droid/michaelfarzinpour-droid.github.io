"""Independent fictional sample: reproduce ITT lift, CI and guardrails."""
import csv,math
from collections import Counter
with open('campaign_records.csv',newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==24000 and len({r['id'] for r in rows})==24000
assert len({r['market'] for r in rows})==8
for r in rows:
    assert int(r['retained'])<=int(r['activated'])
    assert int(r['creator_activated'])<=int(r['activated'])
def arm(rows,name):
    a=[r for r in rows if r['arm']==name]
    n=len(a); k=sum(int(r['activated']) for r in a)
    return n,k/n,sum(float(r['cost_usd']) for r in a)/k,sum(int(r['complaint']) for r in a)/n
for market in ['All']+sorted({r['market'] for r in rows}):
    g=[r for r in rows if market=='All' or r['market']==market]
    n,p,c,gc=arm(g,'Control'); m,q,t,gt=arm(g,'Treatment')
    d=q-p; se=math.sqrt(p*(1-p)/n+q*(1-q)/m)
    lo,hi=d-1.96*se,d+1.96*se
    print(market, 'assigned',n,m,'lift',round(d*100,2),'CI',round(lo*100,2),round(hi*100,2),'CPA',round(t,2),'complaint pp',round((gt-gc)*100,2),'scale candidate',lo>0 and d/p>=.05 and t<=18 and gt-gc<=.01)
