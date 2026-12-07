"""V4 independent scenario analysis. Requires numpy, pandas. All hourly inputs invented."""
import numpy as np,pandas as pd,itertools,json
from pathlib import Path
from model import inputs
P=Path(__file__).parent
T=np.array(list(inputs())); N=len(T); RNG=np.random.default_rng(20261207)
base=dict(growth=5,solar=21000,wind=8500,battery=6500,duration=4,gas=18000,imports=4500,gasprice=85,delay=0)
cases={'Reference':{},'Clean build':dict(solar=29000,wind=12500,battery=9000,duration=6),'Delayed interconnection':dict(solar=29000,wind=12500,battery=9000,duration=6,delay=40,imports=3000),'High demand':dict(growth=12,solar=29000,wind=12500,battery=9000,duration=6),'Long duration':dict(solar=29000,wind=12500,battery=9000,duration=10),'Import constrained':dict(imports=1500),'High fuel':dict(gasprice=145),'Firm capacity':dict(gas=24000,solar=29000,wind=12500,battery=9000,duration=6),'Demand flexibility':dict(growth=0,solar=29000,wind=12500,battery=9000,duration=6),'Wind diversity':dict(solar=24000,wind=17000,battery=9000,duration=6)}
def dispatch(ps, shocks=None, keep=False):
 n=len(ps); a={k:np.array([p[k] for p in ps],float) for k in base}
 soc=np.zeros(n); cap=a['battery']*a['duration']; eta=np.sqrt(.88)
 z=lambda:np.zeros(n)
 sums={k:z() for k in ('load','unserved','shortage_hours','cost','emissions','curtail','clean_served','peak')}
 if shocks is not None:
  loadmult,windmult,gasfrac,impfrac=shocks
 rows=[]
 for t,l,s,w in T:
  i=int(t); day=i//24
  ld=l*(1+a['growth']/100); clean=7000+a['solar']*s+a['wind']*w*(1-a['delay']/100); gascap=a['gas']; impcap=a['imports']
  if shocks is not None:
   ld=ld*loadmult[:,day]; clean=7000+a['solar']*s+a['wind']*w*(1-a['delay']/100)*windmult[:,day]; gascap=gascap*gasfrac[:,day]; impcap=impcap*impfrac[:,day]
  surplus=np.maximum(0,clean-ld); charge=np.minimum(np.minimum(surplus,a['battery']),np.maximum(0,cap-soc)/eta);soc+=charge*eta
  deficit=np.maximum(0,ld-clean); discharge=np.minimum(np.minimum(deficit,a['battery']),soc*eta);soc-=discharge/eta
  residual=deficit-discharge; imp=np.minimum(impcap,residual); gas=np.minimum(gascap,residual-imp); unmet=np.maximum(0,residual-imp-gas);curtail=surplus-charge
  assert np.all(np.abs(clean+discharge+imp+gas+unmet-ld-charge-curtail)<1e-6)
  assert np.all((soc>=-1e-6)&(soc<=cap+1e-6))
  vals=dict(load=ld,unserved=unmet,shortage_hours=(unmet>1e-6),cost=gas*a['gasprice']+imp*105,emissions=gas*.4+imp*.2,curtail=curtail,clean_served=ld-gas-imp-unmet)
  for k,v in vals.items():sums[k]+=v
  sums['peak']=np.maximum(sums['peak'],ld)
  if keep:
   for j in range(n):rows.append((j,i,ld[j],clean[j],charge[j],discharge[j],soc[j],imp[j],gas[j],unmet[j],curtail[j]))
 data=pd.DataFrame(sums)
 # assumed annualized $/kW-year for incremental capacities above reference, storage $/kWh-year
 data['annualized_incremental_capital']=np.maximum(0,a['solar']-base['solar'])*1000*95+np.maximum(0,a['wind']-base['wind'])*1000*140+np.maximum(0,a['gas']-base['gas'])*1000*110+np.maximum(0,cap-base['battery']*base['duration'])*1000*32
 data['screen_cost']=data.cost+data.annualized_incremental_capital+data.unserved*4000
 data['clean_share']=100*data.clean_served/data.load
 return data,rows
ps=[{**base,**p} for p in cases.values()]; result,rows=dispatch(ps,keep=True); result.insert(0,'scenario',list(cases)); result.to_csv(P/'scenarios_v4.csv',index=False)
hourly=pd.DataFrame(rows,columns=['scenario_id','hour','load','clean','charge','discharge','soc','imports','gas','unserved','curtailment']); hourly['scenario_id']=hourly.scenario_id.map(dict(enumerate(cases)));hourly.to_csv(P/'hourly_scenarios.csv',index=False,float_format='%.5f')
# Grid search with explicit constraints, finite candidate set, not global optimization
candidates=[{**base,'solar':s,'wind':w,'battery':b,'duration':d,'gas':g} for s,w,b,d,g in itertools.product([21000,29000,37000],[8500,12500,17000],[6500,10000],[4,8],[18000,24000,30000])]
opt,_=dispatch(candidates);opt=pd.concat([pd.DataFrame(candidates),opt],axis=1);opt['feasible']=(opt.unserved<=1e-6)&(opt.emissions<=35e6)&(opt.annualized_incremental_capital<=6e9);opt=opt.sort_values(['feasible','screen_cost'],ascending=[False,True]);opt.to_csv(P/'optimization.csv',index=False)
# 1000 simulated annual trials, daily weather and simplified availability shocks, same portfolio
n=1000; loadmult=np.clip(RNG.normal(1.015,.035,(n,365)),.9,1.18); windmult=np.clip(RNG.normal(1,.18,(n,365)),.4,1.5);gasfrac=1-.20*(RNG.random((n,365))<.10);impfrac=1-.35*(RNG.random((n,365))<.08)
best=opt.iloc[0]; chosen={k:float(best[k]) for k in base}
mc,_=dispatch([chosen]*n,(loadmult,windmult,gasfrac,impfrac));mc.insert(0,'trial',np.arange(1,n+1));mc.to_csv(P/'monte_carlo.csv',index=False)
# Hourly forecasting: synthetic load, 60% train, 20% calibration, 20% test, fixed 24-hour daily forecast using prior-day observations
y=T[:,1]; t=np.arange(N); h=t%24; day=t//24
X=np.column_stack([np.ones(N),np.sin(2*np.pi*h/24),np.cos(2*np.pi*h/24),np.sin(4*np.pi*h/24),np.cos(4*np.pi*h/24),np.sin(2*np.pi*day/365),np.cos(2*np.pi*day/365)])
cut1=int(.6*N);cut2=int(.8*N); pred0=np.r_[np.repeat(np.nan,24),y[:-24]];coef=np.linalg.lstsq(X[:cut1],y[:cut1],rcond=None)[0];pred1=X@coef
# lag regression with day-ahead lag, no future target access
Z=np.column_stack([X,pred0]);coef=np.linalg.lstsq(Z[24:cut1],y[24:cut1],rcond=None)[0];pred2=Z@coef
metrics=[];out=[]
for label,pred in [('Prior day',pred0),('Calendar regression',pred1),('Calendar + prior day',pred2)]:
 q=np.quantile(np.abs(y[cut1:cut2]-pred[cut1:cut2]),.95);e=y[cut2:]-pred[cut2:];metrics.append(dict(model=label,mae=np.mean(abs(e)),rmse=np.sqrt(np.mean(e**2)),interval_halfwidth=q,test_coverage=np.mean(abs(e)<=q),n_test=len(e)))
 for i in range(cut2,N):out.append((label,i,y[i],pred[i],pred[i]-q,pred[i]+q))
pd.DataFrame(metrics).to_csv(P/'forecast_metrics.csv',index=False);pd.DataFrame(out,columns=['model','hour','actual_synthetic_mw','prediction_mw','lower','upper']).to_csv(P/'forecast_holdout.csv',index=False)
# real annual generation benchmark: rolling 1-year out-of-sample backtest, 2018-25
hist=pd.read_csv(P/'historical_generation.csv');y=hist.total_system_gwh.to_numpy();years=hist.year.to_numpy();obs=[]
for i in range(6,len(y)):
 for label,p in [('Prior year',y[i-1]),('Linear trend',np.polyval(np.polyfit(years[:i],y[:i],1),years[i]))]:obs.append((years[i],label,y[i],p,y[i]-p))
actual=pd.DataFrame(obs,columns=['year','model','actual_gwh','predicted_gwh','error_gwh']);actual.to_csv(P/'historical_backtest.csv',index=False)
# synthetic procurement data, explicit audit exception priority and separate flags
r=np.random.default_rng(41);records=[]
for j in range(240):
 lse=f'LSE-{1+j%12:02}';rid=f'RES-{j+1:04}'; tech=['Solar','Wind','Storage','Geothermal'][j%4]; obligation=round(float(r.uniform(20,350)),1); contract=round(obligation*r.uniform(.75,1.15),1); delayed=j%7==0; evidence='Missing' if j%11==0 else ('Verified' if j%3==0 else 'Pending'); dup=j%23==0 and j>0
 if dup:rid=f'RES-{j:04}'
 due=pd.Timestamp('2030-12-31')+pd.Timedelta(days=(j%4)*365); expected=due+pd.Timedelta(days=120 if delayed else -45)
 verified=contract if evidence=='Verified' and not delayed else 0
 records.append(dict(filing=f'F-{j+1:04}',lse=lse,resource_id=rid,technology=tech,obligation_mw=obligation,contracted_mw=contract,verified_mw=verified,due=str(due.date()),expected=str(expected.date()),evidence=evidence))
df=pd.DataFrame(records);df['duplicate_review']=df.resource_id.duplicated(keep=False);df['schedule_risk']=df.expected>df.due;df['evidence_gap']=df.evidence=='Missing';df['contract_gap']=df.contracted_mw<df.obligation_mw;df['eligible_verified_mw']=np.where(df.duplicate_review,0,df.verified_mw);df['review_status']=np.select([df.duplicate_review,df.evidence_gap,df.schedule_risk,df.contract_gap],['Duplicate review','Evidence gap','Schedule risk','Contract gap'],default='Monitor');df.to_csv(P/'procurement_v4.csv',index=False)
lses=df.groupby('lse').agg(obligation_mw=('obligation_mw','sum'),contracted_mw=('contracted_mw','sum'),eligible_verified_mw=('eligible_verified_mw','sum'),schedule_risks=('schedule_risk','sum'),evidence_gaps=('evidence_gap','sum'),duplicate_reviews=('duplicate_review','sum')).reset_index();lses['verified_gap_mw']=np.maximum(0,lses.obligation_mw-lses.eligible_verified_mw);lses.to_csv(P/'lse_summary.csv',index=False)
# synthetic market diagnostic: inferred prices are not actual LMPs; simple arbitrage screen
hour=np.arange(8760);load=T[:,1];solar=T[:,2];price=40+35*(load-load.mean())/load.std()-75*solar;price=np.clip(price,-100,300)
market=pd.DataFrame({'hour':hour,'illustrative_price_usd_mwh':price,'negative':price<0});market.to_csv(P/'synthetic_prices.csv',index=False)
# 100 MW/400 MWh price-taking simulated battery with fixed threshold and SOC
soc=0;revenue=0;eta=np.sqrt(.88);charged=discharged=0
for pr in price:
 if pr<5:
  c=min(100,(400-soc)/eta);soc+=c*eta;charged+=c;revenue-=c*pr
 elif pr>75:
  d=min(100,soc*eta);soc-=d/eta;discharged+=d;revenue+=d*pr
stats={'scenario_count':len(cases),'hourly_rows':len(hourly),'candidate_count':len(opt),'feasible_count':int(opt.feasible.sum()),'best':{k:(bool(best[k]) if k=='feasible' else float(best[k])) for k in ['solar','wind','battery','duration','gas','unserved','emissions','screen_cost','annualized_incremental_capital','feasible']},'mc':{'trials':n,'mean_unserved_mwh':float(mc.unserved.mean()),'p95_unserved_mwh':float(mc.unserved.quantile(.95)),'mean_shortage_hours':float(mc.shortage_hours.mean()),'any_shortage_pct':float((mc.unserved>1e-6).mean()*100)},'procurement':{'filings':len(df),'lses':len(lses),'duplicate_review_rows':int(df.duplicate_review.sum()),'delayed':int(df.schedule_risk.sum()),'missing':int(df.evidence_gap.sum()),'contract_gap':int(df.contract_gap.sum())},'market':{'negative_hours':int((price<0).sum()),'gross_arbitrage_usd':revenue,'charge_mwh':charged,'discharge_mwh':discharged},'forecast':metrics,'annual_backtest':actual.groupby('model').error_gwh.apply(lambda a:float(abs(a).mean())).to_dict()}
(P/'results.json').write_text(json.dumps(stats,indent=2));print(json.dumps(stats,indent=2))
