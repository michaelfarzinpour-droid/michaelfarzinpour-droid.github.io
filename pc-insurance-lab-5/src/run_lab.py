from pathlib import Path
import json, sqlite3, platform
import numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler, SplineTransformer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import PoissonRegressor, GammaRegressor
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.metrics import mean_poisson_deviance, mean_absolute_error, mean_gamma_deviance
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data'; R=ROOT/'results'; D.mkdir(exist_ok=True); R.mkdir(exist_ok=True)
rng=np.random.default_rng(541963); n=24000
regions=['Coastal urban','Inland urban','Foothill','Mountain','Central valley','Southern inland']; perils=['Wildfire','Fire following earthquake','Earthquake','Flood']
year=np.repeat([2022,2023,2024,2025],n//4); reg=rng.choice(regions,n,p=[.24,.20,.15,.10,.17,.14]); risk=pd.Series(reg).map(dict(zip(regions,[.15,.22,.68,.86,.35,.47]))).to_numpy(); hazard=np.clip(risk+rng.normal(0,.13,n),0,1); mitigation=rng.binomial(1,.35,n); age=rng.integers(1,81,n); tiv=np.round(np.clip(rng.lognormal(np.log(520000),.45,n),150000,2200000),2); exp=rng.uniform(.65,1,n).round(4); ded=rng.choice([1000,2500,5000],n); freq=np.exp(-2.55+.68*hazard+.007*age-.18*mitigation+.08*(year-2022)); counts=rng.poisson(freq*exp); sev=np.exp(9.0+.40*hazard+.003*age+.22*np.log(tiv/500000)-.10*mitigation+.06*(year-2022)); losses=np.array([rng.gamma(2*k,s/2) if k else 0 for k,s in zip(counts,sev)]).round(2); premium=(exp*(1150+950*hazard+0.001*tiv-120*mitigation)*(1+.04*(year-2022))).round(2)
a=pd.DataFrame(dict(policy_year_id=[f'P{i:06}' for i in range(n)],year=year,region=reg,exposure=exp,insured_value=tiv,hazard=hazard.round(5),mitigation=mitigation,building_age=age,deductible=ded,noncat_claim_count=counts,noncat_paid_loss=losses,earned_premium=premium)); raw=a.copy(); raw.loc[0,'exposure']=-1;raw.loc[1,'insured_value']=0;raw.loc[2,'noncat_claim_count']=-1;raw.loc[3,'earned_premium']=-10;raw.loc[4,'hazard']=1.5;raw.loc[5,'region']='UNKNOWN';raw.loc[6,'noncat_paid_loss']=-50;raw.loc[7,'mitigation']=2;raw=pd.concat([raw,raw.iloc[[8,9]]],ignore_index=True);raw.to_csv(D/'policy_year_raw.csv',index=False)
checks={'duplicate':raw.duplicated('policy_year_id',keep='first'),'exposure':~raw.exposure.between(0.0001,1),'insured_value':raw.insured_value<=0,'claim_count':raw.noncat_claim_count<0,'premium':raw.earned_premium<=0,'hazard':~raw.hazard.between(0,1),'region':~raw.region.isin(regions),'loss':raw.noncat_paid_loss<0,'mitigation':~raw.mitigation.isin([0,1])}; mask=pd.DataFrame(checks); quarantine=raw[mask.any(axis=1)].copy();quarantine['reason']=mask[mask.any(axis=1)].apply(lambda x:';'.join(x.index[x]),axis=1); quarantine.to_csv(R/'quarantine.csv',index=False); a=raw[~mask.any(axis=1)].copy(); a.to_csv(D/'policy_year_clean.csv',index=False)
features=['hazard','mitigation','building_age','insured_value','deductible','region','year']; nums=features.copy();nums.remove('region'); train=a.year<=2024; test=a.year==2025; X=a[features]; y=a.noncat_claim_count/a.exposure; w=a.exposure
# fixed split and model specifications; test set not used for tuning. Unknown categories ignored in linear models.
def pre(spline=False):
 return ColumnTransformer([('numeric',make_pipeline(StandardScaler(),SplineTransformer(n_knots=4,degree=2)) if spline else StandardScaler(),nums),('region',OneHotEncoder(handle_unknown='ignore',sparse_output=False),['region'])])
models={'Poisson GLM':make_pipeline(pre(),PoissonRegressor(alpha=.01,max_iter=1000)), 'Spline Poisson (GAM-style)':make_pipeline(pre(True),PoissonRegressor(alpha=.02,max_iter=1000)), 'Boosted trees':make_pipeline(pre(),HistGradientBoostingRegressor(loss='poisson',max_iter=90,max_leaf_nodes=12,random_state=42)), 'Random forest':make_pipeline(pre(),RandomForestRegressor(n_estimators=60,max_depth=6,min_samples_leaf=60,n_jobs=2,random_state=42))}
metrics=[]; preds={}; baseline=np.average(y[train],weights=w[train]); preds['Constant frequency']=np.repeat(baseline,test.sum())
for name,m in models.items():
 m.fit(X[train],y[train],**{m.steps[-1][0]+'__sample_weight':w[train]});preds[name]=np.maximum(m.predict(X[test]),1e-8)
for name,p in preds.items():
 metrics.append(dict(model=name,target='Frequency',deviance=float(mean_poisson_deviance(y[test],p,sample_weight=w[test])),mae=float(mean_absolute_error(y[test],p,sample_weight=w[test])),observed=float(a.loc[test,'noncat_claim_count'].sum()),predicted=float(np.sum(p*w[test]))))
pos=a.noncat_claim_count>0; sevtrain=train&pos; sevtest=test&pos; target=a.noncat_paid_loss/a.noncat_claim_count.replace(0,np.nan); sw=a.noncat_claim_count
severity=make_pipeline(pre(),GammaRegressor(alpha=.01,max_iter=1000)); severity.fit(X[sevtrain],target[sevtrain],gammaregressor__sample_weight=sw[sevtrain]); sevpred=severity.predict(X[test]); sbase=np.average(target[sevtrain],weights=sw[sevtrain]);
for name,p in [('Constant severity',np.repeat(sbase,sevtest.sum())),('Gamma GLM',severity.predict(X[sevtest]))]:
 metrics.append(dict(model=name,target='Severity',deviance=float(mean_gamma_deviance(target[sevtest],p,sample_weight=sw[sevtest])),mae=float(mean_absolute_error(target[sevtest],p,sample_weight=sw[sevtest])),observed=float(a.loc[sevtest,'noncat_paid_loss'].sum()),predicted=float(np.sum(p*sw[sevtest]))))
# Ex ante interpretable GLM baseline; alternative metrics are challenges, not tuned selection.
h=a.loc[test].copy(); h['predicted_claims']=preds['Poisson GLM']*h.exposure;h['predicted_noncat_loss']=h.predicted_claims*sevpred; h['frequency_score']=preds['Poisson GLM'];h['score_band']=pd.qcut(h.frequency_score,10,labels=False,duplicates='drop')+1;h.to_csv(R/'holdout_predictions.csv',index=False)
seg=h.groupby('region',as_index=False).agg(policies=('policy_year_id','count'),exposure=('exposure','sum'),premium=('earned_premium','sum'),actual_claims=('noncat_claim_count','sum'),predicted_claims=('predicted_claims','sum'),actual_loss=('noncat_paid_loss','sum'),predicted_loss=('predicted_noncat_loss','sum'),insured_value=('insured_value','sum'));seg['claim_oe']=seg.actual_claims/seg.predicted_claims; seg['loss_oe']=seg.actual_loss/seg.predicted_loss;seg.to_csv(R/'regional_validation.csv',index=False)
cal=h.groupby('score_band',as_index=False).agg(exposure=('exposure','sum'),actual=('noncat_claim_count','sum'),predicted=('predicted_claims','sum'));cal['oe']=cal.actual/cal.predicted;cal.to_csv(R/'calibration.csv',index=False)
pd.DataFrame(metrics).to_csv(R/'model_metrics.csv',index=False)
# Stochastic illustrative event catalog: regional representative portfolio, not geocoded or commercial model.
# Annual frequency and event loss damage fraction assumed, shared yearly climate factor induces dependence for wildfire/flood.
# Event gross losses are post simplified deductible, capped at regional insured value; no claim-level coverage terms.
params={'Wildfire':(.19,.012),'Fire following earthquake':(.045,.008),'Earthquake':(.055,.030),'Flood':(.16,.006)}; pd.DataFrame([dict(peril=k,base_events_per_region_year=v[0],base_damage_fraction=v[1]) for k,v in params.items()]).to_csv(D/'cat_assumptions.csv',index=False)
N=20000; event=[]; crng=np.random.default_rng(103); shock=crng.lognormal(-.5*.40**2,.40,N); earthquake_shock=crng.lognormal(-.5*.30**2,.30,N); exposure_table=h.groupby('region').agg(tiv=('insured_value','sum'),hazard=('hazard','mean'),mitigation=('mitigation','mean'),policies=('policy_year_id','count'),deductible=('deductible','mean')).reindex(regions)
for region,row in exposure_table.iterrows():
 for peril,(rate,damage) in params.items():
  shared=shock if peril in ('Wildfire','Flood') else earthquake_shock
  lam=rate*(.55+row.hazard)*shared; k=crng.poisson(lam); ids=np.repeat(np.arange(N),k); d=crng.lognormal(-.5*.85**2,.85,len(ids))*damage*(.4+row.hazard)*(1-.25*row.mitigation if peril=='Wildfire' else 1); loss=np.clip(row.tiv*d-row.policies*.04*row.deductible,0,row.tiv);event.extend(zip(ids, [region]*len(ids),[peril]*len(ids),loss))
ev=pd.DataFrame(event,columns=['trial','region','peril','gross_loss']);ev.to_csv(D/'synthetic_event_catalog.csv',index=False)
scenarios=[]; peril_rows=[]; annual_rows=[]; curves=[]; noncat=float(h.predicted_noncat_loss.sum()); P=float(h.earned_premium.sum()); hist_cat=0.7 # sensitivity multiplier only, not observed historical cat data
for factor in [.8,1,1.25,1.5]:
 gross=np.bincount(ev.trial,weights=ev.gross_loss*factor,minlength=N)
 occ=np.zeros(N);np.maximum.at(occ,ev.trial,ev.gross_loss.to_numpy()*factor)
 for peril in perils:
  sub=ev[ev.peril==peril]; p=np.bincount(sub.trial,weights=sub.gross_loss*factor,minlength=N);peril_rows.append(dict(factor=factor,peril=peril,aal=p.mean(),aep_100=np.quantile(p,.99)))
 for attach,limit,prem in [(0,0,0),(5e6,10e6,3.0e6),(10e6,20e6,4.0e6),(20e6,40e6,5.0e6)]:
  recover_event=np.clip(ev.gross_loss.to_numpy()*factor-attach,0,limit); recovery=np.minimum(np.bincount(ev.trial,weights=recover_event,minlength=N),2*limit); net=gross-recovery; ncor=prem-recovery.mean(); indicated=(noncat+gross.mean()+ncor)/(1-.25-.05); scenarios.append(dict(factor=factor,attachment=attach,limit=limit,ceded_premium=prem,aal=gross.mean(),aal_mc_se=gross.std(ddof=1)/np.sqrt(N),expected_recovery=recovery.mean(),illustrative_ncor=ncor,retained_aal=net.mean(),gross_aep_100=np.quantile(gross,.99),gross_oep_100=np.quantile(occ,.99),net_aep_100=np.quantile(net,.99),indicated_premium=indicated,earned_premium=P,rate_change=indicated/P-1));
  if factor==1 and attach in (0,10e6):
   for rp in [2,5,10,20,50,100,200,500]:curves.append(dict(attachment=attach,return_period=rp,gross_aep=np.quantile(gross,1-1/rp),gross_oep=np.quantile(occ,1-1/rp),net_aep=np.quantile(net,1-1/rp)))
  if factor==1 and attach==10e6: annual_rows=pd.DataFrame(dict(trial=np.arange(N),gross_annual_loss=gross,recovery=recovery,net_annual_loss=net,gross_max_event=occ))
pd.DataFrame(scenarios).to_csv(R/'reinsurance_scenarios.csv',index=False); pd.DataFrame(peril_rows).to_csv(R/'peril_summary.csv',index=False);pd.DataFrame(curves).to_csv(R/'exceedance_curves.csv',index=False);annual_rows.to_csv(R/'annual_trials_base.csv',index=False)
# SQLite QA: data lineage and reconciliation, independent arithmetic checks.
con=sqlite3.connect(R/'review.sqlite');a.to_sql('policy_year',con,if_exists='replace',index=False);h.to_sql('holdout',con,if_exists='replace',index=False);ev.to_sql('event_catalog',con,if_exists='replace',index=False);pd.DataFrame(scenarios).to_sql('scenarios',con,if_exists='replace',index=False);con.close()
qa={};defcheck=lambda name,cond:qa.update({name:bool(cond)})
defcheck('raw row count',len(raw)==24002);defcheck('quarantine count',len(quarantine)==10);defcheck('clean unique keys',a.policy_year_id.is_unique);defcheck('clean count',len(a)==23992);defcheck('chronological split',a.loc[train,'year'].max()<a.loc[test,'year'].min());defcheck('positive exposure',a.exposure.gt(0).all());defcheck('claim and loss nonnegative',a.noncat_claim_count.ge(0).all() and a.noncat_paid_loss.ge(0).all());defcheck('zero claims zero loss',a.loc[a.noncat_claim_count==0,'noncat_paid_loss'].eq(0).all());defcheck('holdout region totals',np.isclose(seg.actual_loss.sum(),h.noncat_paid_loss.sum()));defcheck('calibration totals',np.isclose(cal.predicted.sum(),h.predicted_claims.sum()));defcheck('gross less recovery equals net',np.allclose(annual_rows.gross_annual_loss-annual_rows.recovery,annual_rows.net_annual_loss));defcheck('annual recovery cap',annual_rows.recovery.le(40e6).all());defcheck('nonnegative net',annual_rows.net_annual_loss.ge(-1e-7).all());defcheck('trial count',len(annual_rows)==N);defcheck('event gross nonnegative',ev.gross_loss.ge(0).all());defcheck('event and annual totals reconcile',np.isclose(ev.gross_loss.sum(),annual_rows.gross_annual_loss.sum()));
for s in scenarios:
 defcheck(f"rate bridge {s['factor']}/{s['attachment']}",np.isclose(s['indicated_premium'],(noncat+s['retained_aal']+s['ceded_premium'])/.7));
base=next(s for s in scenarios if s['factor']==1 and s['attachment']==10e6);defcheck('base AEP at least OEP',base['gross_aep_100']>=base['gross_oep_100']);defcheck('no reinsurance recovery',all(s['expected_recovery']==0 for s in scenarios if s['attachment']==0));
pd.DataFrame([dict(check=k,passed=v) for k,v in qa.items()]).to_csv(R/'validation_checks.csv',index=False); assert all(qa.values()),qa
summary=dict(raw_rows=len(raw),clean_rows=len(a),quarantined=len(quarantine),training_rows=int(train.sum()),holdout_rows=int(test.sum()),event_count=len(ev),trials=N,checks=len(qa),passed=sum(qa.values()),noncat=noncat,premium=P,metrics=metrics,regions=seg.to_dict('records'),calibration=cal.to_dict('records'),scenarios=scenarios,perils=peril_rows,curves=curves,base=base,qa=qa)
(R/'summary.json').write_text(json.dumps(summary,indent=2)); print(json.dumps({k:summary[k] for k in ('raw_rows','clean_rows','quarantined','training_rows','holdout_rows','event_count','checks','passed','base')},indent=2))
