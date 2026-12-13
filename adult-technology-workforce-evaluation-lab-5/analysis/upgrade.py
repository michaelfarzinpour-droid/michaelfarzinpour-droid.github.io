"""V5 supplement; run build.py first for V4 baseline, then this script. All inputs synthetic."""
from pathlib import Path
import json, sqlite3, numpy as np,pandas as pd
import statsmodels.formula.api as smf
import statsmodels.api as sm
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize
from scipy.stats import t
P=Path(__file__).resolve().parents[1]; D=P/'data'; rng=np.random.default_rng(52026)
l=pd.read_csv(D/'learners.csv'); f=pd.read_csv(D/'followups.csv'); s=pd.read_csv(D/'sites.csv'); w=f.merge(l,on='learner_id',validate='many_to_one').merge(s,on='site_id',validate='many_to_one'); a=w[w.followup_month==12].copy(); c=a[a.responded==1].copy(); results={}; checks={}
def est(m,k):
    v=m.conf_int().loc[k]; return {'estimate':float(m.params[k]),'lo':float(v.iloc[0]),'hi':float(v.iloc[1]),'n':int(m.nobs)}
# Missing-at-random sensitivity: baseline-only response model; nonignorable missingness still possible.
response=smf.logit('responded ~ coaching_offer + baseline_barrier + prior_tech_experience + baseline_annual_earnings + C(site_id)+C(modality)+C(age_band)+C(gender)+C(race_ethnicity)',a).fit(disp=0)
a['response_probability']=response.predict(a); c=a[a.responded==1].copy(); c['ipw']=1/c.response_probability; results['ipw']=est(smf.wls('employed ~ coaching_offer',c,weights=c.ipw).fit(cov_type='HC3'),'coaching_offer'); results['weights']={'min':float(c.ipw.min()),'max':float(c.ipw.max()),'ess':float(c.ipw.sum()**2/(c.ipw**2).sum())}; a[['learner_id','responded','response_probability']].to_csv(D/'response_model.csv',index=False)
# Within-person transitions: only pairs observed at both waves; no imputation.
pivot=w.pivot(index='learner_id',columns='followup_month',values='employed'); rows=[]
for x,y in [(3,6),(6,12),(3,12)]:
    z=pivot[[x,y]].dropna(); counts=pd.crosstab(z[x],z[y]).reindex(index=[0.,1.],columns=[0.,1.],fill_value=0)
    for i in [0,1]:
        for j in [0,1]:rows.append([x,y,i,j,int(counts.loc[i,j]),len(z)])
trans=pd.DataFrame(rows,columns=['from_month','to_month','from_employed','to_employed','count','paired_n']); trans.to_csv(D/'employment_transitions.csv',index=False)
obs=w[w.responded==1].copy(); gee=smf.gee('employed ~ C(followup_month)*coaching_offer + baseline_barrier + prior_tech_experience + C(region)',groups='learner_id',data=obs,family=sm.families.Binomial(),cov_struct=sm.cov_struct.Exchangeable()).fit(); results['gee']={k:est(gee,k) for k in ['C(followup_month)[T.12]','coaching_offer','C(followup_month)[T.12]:coaching_offer']}; results['gee_corr']=float(gee.cov_struct.dep_params)
# Random-campus intercept model on 12m respondent earnings, in thousands of dollars.
c['earnings_k']=c.annual_earnings/1000
mix=smf.mixedlm('earnings_k ~ coaching_offer + baseline_barrier + prior_tech_experience + baseline_annual_earnings + C(modality)',c,groups=c.site_id).fit(method='powell',reml=True,disp=False); results['mixed_model']=est(mix,'coaching_offer'); results['mixed_model']['converged']=bool(mix.converged); results['mixed_model']['campus_variance']=float(mix.cov_re.iloc[0,0]); results['mixed_model']['residual_variance']=float(mix.scale); results['mixed_model']['icc']=float(mix.cov_re.iloc[0,0]/(mix.cov_re.iloc[0,0]+mix.scale))
# Separate synthetic observational rollout fixture, same 12k learners, distinct outcome from original completion.
# Early campuses chosen based on pre-existing baseline barrier rate; all switch at month 19; no staggered TWFE.
rank=l.groupby('site_id').baseline_barrier.mean().sort_values(); early=set(rank.index[:12]); d=l[['learner_id','site_id','cohort_month','baseline_barrier','prior_tech_experience']].copy(); d['early']=d.site_id.isin(early).astype(int); d['post']=(d.cohort_month>=19).astype(int); d['exposed']=d.early*d.post; site_effect=dict(zip(s.site_id,rng.normal(0,.035,len(s)))); prob=.62+d.site_id.map(site_effect)+.002*d.cohort_month-.10*d.baseline_barrier+.05*d.prior_tech_experience+.055*d.exposed; d['practice_completion']=rng.binomial(1,prob.clip(.05,.95)); d.to_csv(D/'quasi_rollout.csv',index=False)
for label,formula,frame,k in [('did','practice_completion ~ exposed + C(site_id)+C(cohort_month)+baseline_barrier+prior_tech_experience',d,'exposed'),('did_unadjusted','practice_completion ~ exposed+C(site_id)+C(cohort_month)',d,'exposed')]:
    m=smf.ols(formula,frame).fit(cov_type='cluster',cov_kwds={'groups':frame.site_id},use_t=True); results[label]=est(m,k)
pre=d[d.post==0].copy(); pre['placebo']=pre.early*(pre.cohort_month>=10); results['placebo']=est(smf.ols('practice_completion ~ placebo+C(site_id)+C(cohort_month)',pre).fit(cov_type='cluster',cov_kwds={'groups':pre.site_id},use_t=True),'placebo'); results['rollout_assumed_effect']=.055
power=NormalIndPower(); results['power']={'baseline':.73,'target':.78,'alpha':.05,'power':.8,'n_per_arm':int(np.ceil(power.solve_power(proportion_effectsize(.78,.73),power=.8,alpha=.05,ratio=1)))}; results['power']['n_per_arm_with_20pct_loss']=int(np.ceil(results['power']['n_per_arm']/.8))
# MNAR grid: missing employment rates independently shifted from observed arm rates.
rows=[]
for delta0 in [-.3,-.15,0,.15,.3]:
 for delta1 in [-.3,-.15,0,.15,.3]:
  rates=[]
  for g,delta in [(0,delta0),(1,delta1)]:
   z=a[a.coaching_offer==g]; p=z.employed.mean(); cov=z.responded.mean(); rates.append(cov*p+(1-cov)*np.clip(p+delta,0,1))
  rows.append([delta0,delta1,*rates,rates[1]-rates[0]])
pd.DataFrame(rows,columns=['delta_control','delta_offer','control_rate','offer_rate','contrast']).to_csv(D/'mnar_grid.csv',index=False)
# CRM staging and injected defects, never overwrite clean original data.
raw=l[['learner_id','site_id','cohort_month','modality','track','completed','credential_earned']].copy(); raw.insert(0,'row_id',[f'R{i:05}' for i in range(1,len(raw)+1)]); raw['updated_day']=raw.cohort_month*30; defects=[]
for idx in range(4):
    raw.loc[idx,'site_id']='UNKNOWN'; defects.append((raw.loc[idx,'row_id'],'unknown_site'))
for idx in range(4,8):
    raw.loc[idx,'cohort_month']=99; defects.append((raw.loc[idx,'row_id'],'invalid_cohort'))
for idx in range(8,12):
    raw.loc[idx,['completed','credential_earned']]=[0,1]; defects.append((raw.loc[idx,'row_id'],'credential_without_completion'))
for idx in range(12,16):
    z=raw.loc[idx].copy(); z.row_id=f'D{idx:05}'; raw=pd.concat([raw,pd.DataFrame([z])],ignore_index=True); defects.append((z.row_id,'duplicate_learner'))
issues=[]; dup=raw.duplicated('learner_id',keep='first');
for mask,code in [(~raw.site_id.isin(s.site_id),'unknown_site'),(~raw.cohort_month.between(1,36),'invalid_cohort'),((raw.completed==0)&(raw.credential_earned==1),'credential_without_completion'),(dup,'duplicate_learner')]:
    issues.extend((r,code) for r in raw.loc[mask,'row_id'])
raw.to_csv(D/'crm_staging.csv',index=False); pd.DataFrame(issues,columns=['row_id','issue']).to_csv(D/'crm_exceptions.csv',index=False); clean=raw[~raw.row_id.isin([r for r,k in issues])]; clean.to_csv(D/'crm_quarantine_pass.csv',index=False); results['crm']={'staged':len(raw),'flagged':len(issues),'accepted':len(clean),'expected_original':len(l),'exact_seed_recovery':set(issues)==set(defects)}
# 60+ distinct data and analysis invariants, including per-campus/wave reconciliation.
for site in s.site_id:
 checks[f'{site}: learner uniqueness']=not l[l.site_id==site].learner_id.duplicated().any()
 checks[f'{site}: three followups per learner']=len(w[w.site_id==site])==3*len(l[l.site_id==site])
for wave in [3,6,12]:
 z=w[w.followup_month==wave]; checks[f'{wave}m unique']=z.learner_id.is_unique; checks[f'{wave}m denominator']=len(z)==12000; checks[f'{wave}m missing outcomes']=z.loc[z.responded==0,['employed','annual_earnings','tech_employed']].isna().all().all(); checks[f'{wave}m employed bounds']=z.employed.dropna().isin([0,1]).all()
checks.update({'rollout 12 early sites':d[d.early==1].site_id.nunique()==12,'no treatment before month 19':d[d.post==0].exposed.sum()==0,'all treated post':(d[d.post==1].exposed==d[d.post==1].early).all(),'rollout 12000':len(d)==12000,'probability range':a.response_probability.between(0,1).all(),'positive finite weights':np.isfinite(c.ipw).all() and (c.ipw>=1).all(),'ESS <= n':results['weights']['ess']<=len(c),'GEE converged':gee.converged,'mixed converged':mix.converged,'CRM seeded recovery':set(issues)==set(defects),'CRM reconciliation':len(clean)+len(set(r for r,k in issues))==len(raw),'CRM accepted uniqueness':clean.learner_id.is_unique,'power positive':results['power']['n_per_arm']>0,'transition row totals':all(g['count'].sum()==g.paired_n.iloc[0] for _,g in trans.groupby(['from_month','to_month']))})
con=sqlite3.connect(D/'synthetic_crm.sqlite');
for name,df in [('quasi_rollout',d),('crm_staging',raw),('crm_exceptions',pd.DataFrame(issues,columns=['row_id','issue'])),('employment_transitions',trans),('response_model',a[['learner_id','responded','response_probability']])]:df.to_sql(name,con,index=False,if_exists='replace')
con.close(); results['checks_passed']=int(sum(checks.values())); results['checks_total']=len(checks); pd.DataFrame({'check':list(checks),'passed':list(checks.values())}).to_csv(D/'validation_v5.csv',index=False); (D/'results_v5.json').write_text(json.dumps(results,indent=2)); print(json.dumps(results,indent=2)); assert all(checks.values())
