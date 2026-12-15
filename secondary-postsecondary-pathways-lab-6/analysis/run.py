from pathlib import Path
import json, numpy as np, pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import norm, t
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data'; O=ROOT/'results'; D.mkdir(exist_ok=True); O.mkdir(exist_ok=True)
rng=np.random.default_rng(5142026)
# Repeated graduation cohorts, common intervention date. Distinct randomized and RD samples below.
rows=[]
for d in range(40):
    de=rng.uniform(-.055,.055); treated=int(d<20)
    for s in range(2):
        school=d*2+s; se=rng.uniform(-.035,.035)
        for year in range(2016,2024):
            for j in range(32):
                low=int(rng.random()<.43); rural=int(d%5<2); gpa=rng.uniform(2,4); post=int(year>=2020); exposure=treated*post
                p=.56+de+se+.009*(year-2016)-.10*low+.075*(gpa-3)+.06*exposure
                en=int(rng.random()<p); persist=int(en and rng.random()<(.75-.06*low+.035*exposure)); cred=int(persist and rng.random()<(.48-.05*low+.025*exposure)); job=int(rng.random()<(.53+.06*(1-en)+.035*exposure))
                dual=int(rng.random()<(.25-.08*low+.18*exposure+.06*(gpa-3))); cte=int(rng.random()<(.38+.07*rural)); wbl=int(cte and rng.random()<(.30+.12*exposure)); ap=int(rng.random()<(.34-.09*low+.08*(gpa-3)))
                rows.append([f'S{len(rows)+1:06}',f'D{d+1:02}',f'H{school+1:02}',year,treated,post,exposure,low,rural,gpa,dual,cte,wbl,ap,en,persist,cred,job])
cols='student_id district school cohort treated post exposure low_income rural gpa dual_enrollment cte work_based_learning advanced_coursework enrolled persisted credential employed'.split()
a=pd.DataFrame(rows,columns=cols); a.to_csv(D/'synthetic_cohorts.csv',index=False)
# longitudinal follow-up waves, with missingness kept distinct from zero
long=[]
for wave,col in [(1,'enrolled'),(2,'persisted'),(3,'credential')]:
    w=a[['student_id','district','school','cohort','low_income','exposure']].copy(); w['wave']=wave; w['outcome_name']=col; w['outcome']=a[col].astype(float); w['observed']=(rng.random(len(a))>(.025+.025*wave+.025*a.low_income)).astype(int); w.loc[w.observed==0,'outcome']=np.nan; long.append(w)
l=pd.concat(long,ignore_index=True); l.to_csv(D/'synthetic_followup.csv',index=False)
# RD: independent eligibility cohort, sharp threshold, linear slopes, known jump 0.08
n=8000; x=rng.uniform(-20,20,n); elig=(x>=0).astype(int); school=rng.integers(1,81,n); low=rng.binomial(1,.43,n); p=.53+.007*x+.08*elig-.07*low
rd=pd.DataFrame(dict(id=[f'RD{i:05}' for i in range(n)],school=school,score=x+70,running=x,eligible=elig,low_income=low,enrolled=rng.binomial(1,p))); rd.to_csv(D/'synthetic_rd.csv',index=False)
# RCT: individual random assignment within schools; treatment assignment, not takeup
n=4800; school=np.repeat(np.arange(1,81),60); z=np.concatenate([rng.permutation(np.repeat([0,1],30)) for _ in range(80)]); low=rng.binomial(1,.43,n); base=rng.uniform(2,4,n); p=.54-.07*low+.06*(base-3)+.045*z
rct=pd.DataFrame(dict(id=[f'RCT{i:05}' for i in range(n)],school=school,offer=z,low_income=low,gpa=base,enrolled=rng.binomial(1,p))); rct.to_csv(D/'synthetic_rct.csv',index=False)
results=[]
def fit(name,formula,data,term,cluster,truth=None):
    m=smf.ols(formula,data).fit(cov_type='cluster',cov_kwds={'groups':data[cluster]},use_t=True); ci=m.conf_int().loc[term]; results.append(dict(model=name,estimate=m.params[term],se=m.bse[term],lower=ci.iloc[0],upper=ci.iloc[1],p=m.pvalues[term],n=int(m.nobs),clusters=data[cluster].nunique(),truth=truth)); return m
m=fit('DiD / district and cohort FE','enrolled ~ exposure + C(district) + C(cohort) + low_income + gpa',a,'exposure','district',.06)
# placebo restricted to pre period
pre=a[a.cohort<2020].copy(); pre['placebo']=pre.treated*(pre.cohort>=2018); fit('Pre-policy placebo','enrolled ~ placebo + C(district) + C(cohort) + low_income + gpa',pre,'placebo','district',0)
# Event study omitted 2019; leads diagnostic
es=a.copy(); terms=[]
for yr in range(2016,2024):
    if yr==2019: continue
    term=f'e{yr}'; es[term]=es.treated*(es.cohort==yr); terms.append(term)
em=smf.ols('enrolled ~ '+' + '.join(terms)+' + C(district) + C(cohort) + low_income + gpa',es).fit(cov_type='cluster',cov_kwds={'groups':es.district},use_t=True)
event=[]
for yr in range(2016,2024):
    term=f'e{yr}'
    if yr==2019: event.append(dict(year=yr,estimate=0,lower=0,upper=0)); continue
    ci=em.conf_int().loc[term]; event.append(dict(year=yr,estimate=em.params[term],lower=ci.iloc[0],upper=ci.iloc[1]))
pd.DataFrame(event).to_csv(O/'event_study.csv',index=False)
pretrend=float(em.f_test('e2016=0,e2017=0,e2018=0').pvalue)
# Comparative ITS: differential level and slope after interruption, linear group-specific trend
b=a.copy(); b['time']=b.cohort-2020; b['after_time']=b.time.clip(lower=0); b['difftrend']=b.treated*b.time; b['diffslope']=b.treated*b.after_time
fit('Comparative ITS level change','enrolled ~ C(district) + time + post + after_time + difftrend + exposure + diffslope',b,'exposure','district',.06)
fit('Comparative ITS slope change','enrolled ~ C(district) + time + post + after_time + difftrend + exposure + diffslope',b,'diffslope','district',0)
# RD local linear estimates with triangular weights omitted: uniform kernel, symmetric windows
for bw in [5,10,15]:
    sub=rd[rd.running.abs()<=bw]; fit(f'RD bandwidth ±{bw}','enrolled ~ eligible * running + low_income',sub,'eligible','school',.08)
fit('RD covariate continuity ±10','low_income ~ eligible * running',rd[rd.running.abs()<=10],'eligible','school',0)
fit('RCT advising ITT','enrolled ~ offer + C(school) + low_income + gpa',rct,'offer','school',.045)
fit('RCT baseline GPA balance','gpa ~ offer + C(school)',rct,'offer','school',0)
fit('DiD low-income subgroup','enrolled ~ exposure + C(district) + C(cohort) + gpa',a[a.low_income==1],'exposure','district',.06)
fit('DiD other-income subgroup','enrolled ~ exposure + C(district) + C(cohort) + gpa',a[a.low_income==0],'exposure','district',.06)
# missing outcome bounds on full cohort denominators, not causal bounds
bounds=[]
for (wave,ex),g in l.groupby(['wave','exposure']):
    n=len(g); k=g.outcome.sum(); missing=int(g.outcome.isna().sum()); bounds.append(dict(wave=int(wave),exposure=int(ex),n=n,missing=missing,observed_rate=float(g.outcome.mean()),lower=float(k/n),upper=float((k+missing)/n)))
trends=a.groupby(['cohort','treated']).enrolled.agg(['mean','size']).reset_index(); trends.to_csv(O/'trends.csv',index=False)
subgroup=a.groupby(['low_income','exposure'])[['dual_enrollment','cte','work_based_learning','advanced_coursework','enrolled','persisted','credential','employed']].mean().reset_index(); subgroup.to_csv(O/'subgroups.csv',index=False)
res=pd.DataFrame(results); res.to_csv(O/'model_results.csv',index=False); pd.DataFrame(bounds).to_csv(O/'missingness_bounds.csv',index=False)
# analytic planning power approximation: equal groups, cluster design effect, no covariate gain
power=[]
for icc in [.01,.03,.05,.10]:
    for k in [40,60,80,100]:
        size=60; de=1+(size-1)*icc; se=(4*.55*.45*de/(k*size))**.5; mde=(t.ppf(.975,k-2)+norm.ppf(.8))*se; power.append(dict(clusters=k,students_per_cluster=size,icc=icc,design_effect=de,mde=mde))
pd.DataFrame(power).to_csv(O/'power_grid.csv',index=False)
checks={
'cohort row count':len(a)==20480,'unique cohort ids':a.student_id.is_unique,'40 districts':a.district.nunique()==40,'80 schools':a.school.nunique()==80,'8 cohorts':a.cohort.nunique()==8,'school district nesting':a.groupby('school').district.nunique().max()==1,'32 students per school cohort':a.groupby(['school','cohort']).size().eq(32).all(),'exposure coding':(a.exposure==a.treated*a.post).all(),'post coding':(a.post==(a.cohort>=2020)).all(),'equal treatment district counts':a.groupby('treated').district.nunique().eq(20).all(),'gpa range':a.gpa.between(2,4).all(),'work learning subset CTE':(a.work_based_learning<=a.cte).all(),'persistence nested':(a.persisted<=a.enrolled).all(),'credential nested':(a.credential<=a.persisted).all(),'wave count':len(l)==61440,'unique id wave':not l.duplicated(['student_id','wave']).any(),'wave linkage':set(l.student_id)==set(a.student_id),'missingness indicator':(l.outcome.isna()==(l.observed==0)).all(),'RD sample':len(rd)==8000,'RD unique ids':rd.id.is_unique,'RD eligibility':(rd.eligible==(rd.score>=70)).all(),'RCT sample':len(rct)==4800,'RCT unique ids':rct.id.is_unique,'RCT balanced school assignment':rct.groupby('school').offer.sum().eq(30).all(),'RCT 60 per school':rct.groupby('school').size().eq(60).all(),'finite coefficients':np.isfinite(res.estimate).all(),'positive SE':(res.se>0).all(),'ordered CI':((res.lower<=res.estimate)&(res.estimate<=res.upper)).all(),'event reference':event[3]['estimate']==0,'bounds ordered':all(x['lower']<=x['observed_rate']<=x['upper'] for x in bounds),'power monotonic clusters':all(pd.DataFrame(power).groupby('icc').mde.apply(lambda s:s.is_monotonic_decreasing))}
for c in ['treated','post','exposure','low_income','rural','dual_enrollment','cte','work_based_learning','advanced_coursework','enrolled','persisted','credential','employed']: checks['binary '+c]=a[c].isin([0,1]).all()
checks={k:bool(v) for k,v in checks.items()}; pd.DataFrame([{'check':k,'pass':v} for k,v in checks.items()]).to_csv(O/'validation.csv',index=False); assert all(checks.values()),checks
summary={'models':json.loads(res.to_json(orient='records')),'event':event,'trends':json.loads(trends.to_json(orient='records')),'subgroups':json.loads(subgroup.to_json(orient='records')),'bounds':bounds,'power':power,'checks':checks,'pretrend_p':pretrend,'rd_density_counts':{'left':int(((rd.running>=-5)&(rd.running<0)).sum()),'right':int(((rd.running>=0)&(rd.running<=5)).sum())},'counts':{'students':len(a),'waves':len(l),'rd':len(rd),'rct':len(rct),'schools':80,'districts':40}}
(O/'summary.json').write_text(json.dumps(summary,indent=2)); print(res.to_string(index=False)); print(f'{sum(checks.values())}/{len(checks)} checks passed; pretrend p={pretrend:.3f}')
