"""Illustrative hourly dispatch; not an official CPUC/CAISO model. Python 3, stdlib only."""
import math,csv,json
from pathlib import Path
P=Path(__file__).parent
def inputs():
 for t in range(8760):
  d,h=divmod(t,24)
  seasonal=math.cos(2*math.pi*(d-205)/365)
  load=27000+5200*seasonal+5200*math.exp(-((h-18)/4)**2)+1300*math.cos(t*.19)
  solar=max(0,math.sin(math.pi*(h-6)/12))*(.85+.15*seasonal)
  wind=.35+.14*math.sin(t*.073)+.08*math.cos(t*.021)
  yield t,load,solar,wind
def simulate(growth=5,solar=21000,wind=8500,battery=6500,duration=4,gas=18000,imports=4500,gasprice=85,delay=0):
 rows=[]; soc=0; eta=math.sqrt(.88); cap=battery*duration
 for t,base,s,w in inputs():
  load=base*(1+growth/100); clean=7000+solar*s+wind*w*(1-delay/100)
  surplus=max(0,clean-load); charge=min(surplus,battery,(cap-soc)/eta); soc+=charge*eta
  deficit=max(0,load-clean); discharge=min(deficit,battery,soc*eta); soc-=discharge/eta
  residual=deficit-discharge; imp=min(imports,residual); fossil=min(gas,residual-imp); unmet=max(0,residual-imp-fossil)
  curtail=surplus-charge; cost=fossil*gasprice+imp*105
  rows.append(dict(hour=t,load=load,clean=clean,charge=charge,discharge=discharge,soc=soc,imports=imp,gas=fossil,unserved=unmet,curtailment=curtail,cost=cost,emissions=fossil*.4+imp*.2))
 return rows
def summary(r):
 total=lambda k:sum(a[k] for a in r)
 return dict(load_mwh=total('load'),peak_mw=max(a['load'] for a in r),unserved_mwh=total('unserved'),shortage_hours=sum(a['unserved']>1e-6 for a in r),variable_cost_usd=total('cost'),emissions_t=total('emissions'),curtailment_mwh=total('curtailment'),clean_served_pct=100*(total('load')-total('gas')-total('imports')-total('unserved'))/total('load'))
SCENARIOS={'Reference':{},'Clean build':dict(solar=29000,wind=12500,battery=9000,duration=6),'Delayed interconnection':dict(solar=29000,wind=12500,battery=9000,duration=6,delay=40,imports=3000),'High demand':dict(growth=12,solar=29000,wind=12500,battery=9000,duration=6)}
if __name__=='__main__':
 output=[]
 for n,s in SCENARIOS.items():
  rows=simulate(**s); output.append(dict(scenario=n,**summary(rows)))
  for r in rows:
   assert r['soc']>=-1e-6 and abs(r['clean']+r['discharge']+r['imports']+r['gas']+r['unserved']-r['load']-r['charge']-r['curtailment'])<1e-6
  if n=='Reference':
   with open(P/'hourly_reference.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 with open(P/'scenario_summary.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=output[0]);w.writeheader();w.writerows(output)
 print(json.dumps(output,indent=2))
