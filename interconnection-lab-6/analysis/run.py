"""Reproducible synthetic 12 representative-day model; NOT a power-flow or tariff compliance tool."""
import numpy as np, csv, json, itertools
from pathlib import Path
P=Path(__file__).resolve().parents[1]; D=P/'data'; D.mkdir(exist_ok=True)
rng=np.random.default_rng(621)
def write(name,rows):
 with (D/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
checks=[]
def ck(name,test):
 assert bool(test),name
 checks.append({'check':name,'status':'PASS'})
F=60; N=2400; H=288; hours=np.tile(np.arange(24),12); months=np.repeat(np.arange(1,13),24)
load_shape=.55+.24*np.exp(-((hours-19)/3.5)**2)+.11*np.exp(-((hours-8)/3)**2)
solar=np.maximum(0,np.sin(np.pi*(hours-6)/12))* (.75+.2*np.sin((months-3)*np.pi/6))
ratings=rng.uniform(2.5,7,F); reverse=ratings*rng.uniform(.22,.50,F); existing=rng.uniform(.3,1.5,F)
base=ratings[:,None]*load_shape[None,:]*(.82+.16*np.cos((months-7)*np.pi/6))[None,:]-existing[:,None]*solar
feed=[dict(feeder=f'F{i+1:03}',fictional_territory=['SCE','PG&E','SDG&E'][i%3],import_limit_MW=round(ratings[i],6),reverse_limit_MW=round(reverse[i],6),existing_pv_MW=round(existing[i],6)) for i in range(F)]
write('feeders.csv',feed)
app=[]; fi=rng.permutation(np.repeat(np.arange(F),40)); typ=rng.choice(['PV','PV+storage','storage','load'],N,p=[.38,.30,.20,.12]); pv=np.where(np.isin(typ,['PV','PV+storage']),rng.uniform(.015,.25,N),0); bat=np.where(np.isin(typ,['PV+storage','storage']),rng.uniform(.02,.20,N),0); load=np.where(typ=='load',rng.uniform(.03,.25,N),0); priority=rng.random(N)<.32; complete=rng.random(N)>.1; cert=(bat+pv==0)|(rng.random(N)>.08)
for j in range(N): app.append(dict(application=f'A{j+1:04}',feeder=feed[fi[j]]['feeder'],technology=typ[j],pv_MW=round(pv[j],6),battery_MW=round(bat[j],6),battery_MWh=round(2*bat[j],6),new_load_MW=round(load[j],6),illustrative_priority_group=int(priority[j]),complete=int(complete[j]),equipment_documented=int(cert[j])))
write('applications.csv',app)
# two hours charge, 1.8 hours equivalent discharge over two hours; efficiency 90%; start/end zero; no simultaneous charge/discharge
charge=np.isin(hours,[11,12]).astype(float); discharge=np.isin(hours,[18,19]).astype(float)*.9
policies=[('Baseline',0,False,0),('Intake reform',7,False,0),('Hourly PV curtailment',0,True,0),('Managed storage',0,False,1),('Combined pilot',7,True,1),('Targeted assistance',7,False,0)]

def simulate(policy, lm=1.,rm=1.,sm=1.,cm=1., detail=False):
 name,daysave,cap,managed=policy; net=base*lm; results=[]; curtail=0.; accepted=0; total_cost=0; times=[]; group=[0,0]; denom=[0,0]; soc_err=0; violations=0
 # no negative headroom from existing conditions: base is within synthetic limits by construction at tested stress levels? use gate baseline violations separately
 imp=ratings*rm; rev=reverse*rm
 baseline_violation=int(np.count_nonzero((net>imp[:,None]+1e-9)|(net< -rev[:,None]-1e-9)))
 for j in range(N):
  i=fi[j]; g=int(priority[j]); denom[g]+=1; p=pv[j]*sm*solar; ch=bat[j]*charge; dis=bat[j]*discharge
  if managed: ch=np.roll(ch.reshape(12,24),1,axis=1).ravel(); dis=np.roll(dis.reshape(12,24),1,axis=1).ravel()
  if typ[j]=='load': delta=load[j]*load_shape
  else: delta=ch-dis-p
  orig=delta.copy(); status='candidate'; reason='within simplified envelope'; cost=0; c=0
  if not complete[j] or not cert[j]: status='hold';reason='missing intake or equipment documentation';days=0
  else:
   trial=net[i]+delta
   if cap and pv[j]>0:
    # Curtail PV only; preserve battery schedule and load. Never use a cap to fix an import breach.
    cut=np.minimum(p,np.maximum(0,-rev[i]-trial));delta=delta+cut; c=float(cut.sum());trial=net[i]+delta
   if np.any(trial>imp[i]+1e-9) or np.any(trial< -rev[i]-1e-9): status='engineering referral';reason='hourly envelope exceeded';days=70-daysave;cost=(15000+200000*float(max(0,(trial-imp[i]).max(),(-rev[i]-trial).max())))*cm;c=0
   else:
    net[i]=trial;accepted+=1;group[g]+=1;days=34-daysave+(4 if c>1e-8 else 0);cost=(1500+ (3000 if c>1e-8 else 0)+ (2000 if managed and bat[j]>0 else 0))*cm;curtail+=c
   if name=='Targeted assistance' and g: days=max(1,days-3);cost+=500*cm
   times.append(days);total_cost+=cost
  if detail: results.append(dict(policy=name,application=app[j]['application'],status=status,reason=reason,modeled_days=days if status!='hold' else '',illustrative_cost_USD=round(cost,2),curtailed_sample_MWh=round(c,6)))
 # count constraint hours (includes baseline stressed hours, not claims about actual reliability)
 violations=int(np.count_nonzero((net>imp[:,None]+1e-9)|(net< -rev[:,None]-1e-9)))
 summary=dict(policy=name,candidates=accepted,referrals=len(times)-accepted,holds=N-len(times),median_days=float(np.median(times)),sample_curtailed_MWh=round(curtail,3),illustrative_cost_USD=round(total_cost,2),priority_candidate_pct=round(100*group[1]/denom[1],2),other_candidate_pct=round(100*group[0]/denom[0],2),baseline_breach_hours=baseline_violation,final_breach_hours=violations)
 return summary,results,net
summ=[]; records=[]; hourly=[]; profile={}
for p in policies:
 s,r,net=simulate(p,detail=True);summ.append(s);records+=r
 ck(p[0]+' reconciles all applications',s['candidates']+s['referrals']+s['holds']==N);ck(p[0]+' no incremental envelope breaches',s['final_breach_hours']<=s['baseline_breach_hours']);ck(p[0]+' nonnegative costs',s['illustrative_cost_USD']>=0);ck(p[0]+' status count',len(r)==N)
 for i in range(F):
  for h in range(H): hourly.append(dict(policy=p[0],feeder=feed[i]['feeder'],month=int(months[h]),hour=int(hours[h]),base_net_MW=round(base[i,h],6),final_net_MW=round(net[i,h],6),import_limit_MW=round(ratings[i],6),reverse_limit_MW=round(reverse[i],6)))
 profile[p[0]]=[round(float(x),4) for x in net[0,144:168]]
write('policy_summary.csv',summ);write('scenario_results.csv',records);write('hourly_profiles.csv',hourly)
sens=[]
for a,b,c,d in itertools.product([.9,1,1.1],[.9,1,1.1],[.8,1,1.2],[.8,1,1.2]):
 s,_,_=simulate(policies[4],a,b,c,d);sens.append(dict(load_multiplier=a,limit_multiplier=b,solar_multiplier=c,cost_multiplier=d,**s));ck(f'sensitivity {len(sens)} reconciliation',s['candidates']+s['referrals']+s['holds']==N);ck(f'sensitivity {len(sens)} nonincremental breaches',s['final_breach_hours']<=s['baseline_breach_hours'])
write('sensitivity.csv',sens)
ck('unique applications',len(set(x['application'] for x in app))==N);ck('60 feeders',len(feed)==60);ck('40 applications each',np.all(np.bincount(fi)==40));ck('81 sensitivities',len(sens)==81);ck('14400 scenarios',len(records)==14400);ck('103680 hourly records',len(hourly)==103680);ck('energy balance by day',np.allclose(charge.reshape(12,24).sum(1)*.9,discharge.reshape(12,24).sum(1)));ck('no simultaneous charging and discharging',not np.any(charge*discharge));ck('intake reform same candidate count',summ[0]['candidates']==summ[1]['candidates']);ck('fixed cap nonnegative curtailment',summ[2]['sample_curtailed_MWh']>=0);ck('exact baseline sensitivity',next(x for x in sens if all(x[k]==1 for k in ['load_multiplier','limit_multiplier','solar_multiplier','cost_multiplier']))['candidates']==summ[4]['candidates']);ck('all application data fictional',all(x['feeder'].startswith('F') for x in app))
write('validation.csv',checks)
(P/'analysis'/'results.json').write_text(json.dumps(dict(summary=summ,sensitivity=sens,profile=profile,checks=len(checks),limits=[round(float(ratings[0]),4),round(float(reverse[0]),4)]),indent=2))
print(json.dumps(summ,indent=2));print(len(checks),'checks passed')
