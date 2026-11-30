"""Independent validation of synthetic joins, default optimization, and discounted cashflow.
Run from any directory with the CSV files next to this script."""
import csv, math,itertools
from pathlib import Path
D=Path(__file__).parent
def read(n):
 with (D/n).open(newline='') as f:return list(csv.DictReader(f))
p=read('properties.csv'); a=read('attendance.csv');m=read('markets.csv');s=read('employee_survey.csv');e=read('public_market_evidence.csv')
for x in p:
 for k in ['sf','desks','employees','rent','opex','expiry','peak']:x[k]=float(x[k])
assert len(p)==12 and len(a)==720 and len(s)==240 and len(e)==6
assert len({(x['property_id'],x['date']) for x in a})==720
assert {x['market_id'] for x in e}=={x['id'] for x in m}
for x in p:
 z=[int(y['attendance']) for y in a if y['property_id']==x['id']]
 assert len(z)==60 and max(z)==x['peak'] and min(z)>=0 and max(z)<=x['desks']
eligible=[x for x in p if x['expiry']<=2029]
best=(-1,None)
for bits in itertools.product([False,True],repeat=len(eligible)):
 selected={x['id'] for x,b in zip(eligible,bits) if b};feasible=True;save=0
 for x in eligible:
  h=next(y for y in p if y['market']==x['market'] and y['expiry']>2029)
  hp,ap=math.ceil(h['peak']*1.08),math.ceil(x['peak']*1.08)
  if x['id'] in selected:
   feasible &= hp+ap<=h['desks']*.9
   save+=x['sf']*(x['rent']*1.06+x['opex'])
  else:feasible &= hp<=h['desks']*.9 and ap<=x['desks']*.9
 if feasible and save>best[0]:best=(save,selected)
assert best[1]=={'LA-02','SLC-02','CHI-02'}
assert round(best[0])==3076418
print('12 properties, 720 unique attendance rows, 240 synthetic survey responses, 6 public evidence rows: reconciled.')
print('64 combinations evaluated; optimum:',', '.join(sorted(best[1])), 'annual run-rate savings',round(best[0],2))
npv=0; cash=[]
for y in range(2027,2032):
 t=y-2026;base=0;actual=0;move=0
 for x in p:
  renewal=1.06 if x['expiry']<=2029 and y>x['expiry'] else 1
  val=x['sf']*(x['rent']*1.03**t*renewal+x['opex']*1.03**t)
  base+=val
  if not (x['id'] in best[1] and y>x['expiry']):actual+=val
  if x['id'] in best[1] and y==x['expiry']:move+=x['employees']*4500+100000
 net=base-actual-move;npv+=net/1.08**t;cash.append(net)
 print(y, 'net cash flow',round(net,2))
print('Five-year incremental NPV at 8%:',round(npv,2))
