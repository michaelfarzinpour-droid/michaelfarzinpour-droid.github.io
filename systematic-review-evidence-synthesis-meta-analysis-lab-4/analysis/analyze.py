"""Executed analysis: public benchmark and distinct synthetic workflow. Python 3 + numpy, scipy, pandas, matplotlib."""
from pathlib import Path
import json,sys,platform
import numpy as np,pandas as pd
from scipy.optimize import minimize, minimize_scalar
from scipy.linalg import cho_factor,cho_solve
from scipy.stats import norm,t,chi2
import scipy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data'; O=ROOT/'outputs'; O.mkdir(exist_ok=True)
d=pd.read_csv(D/'public_school_calendar.csv')
checks=[]
def ck(name, condition, detail=''):
    checks.append({'check':name,'passed':bool(condition),'detail':str(detail)})
    if not condition: raise AssertionError(name)
def py(v): return float(v)
def reml(y,v,groups=None,X=None):
    y=np.array(y,float);v=np.array(v,float);n=len(y); X=np.ones((n,1)) if X is None else np.asarray(X,float); p=X.shape[1]
    Z=None if groups is None else (np.asarray(groups)[:,None]==np.asarray(groups)[None,:]).astype(float)
    def evaluate(theta):
        C=np.diag(v+theta[-1])
        if Z is not None: C=C+theta[0]*Z
        c=cho_factor(C,lower=True); wx=cho_solve(c,X); wy=cho_solve(c,y)
        info=X.T@wx; cb=np.linalg.inv(info); beta=cb@(X.T@wy); r=y-X@beta
        ll=.5*(2*np.log(np.diag(c[0])).sum()+np.linalg.slogdet(info)[1]+r@cho_solve(c,r))
        return ll,beta,cb
    if Z is None:
        fit=minimize_scalar(lambda z:evaluate([z])[0],bounds=(0,3),method='bounded',options={'xatol':1e-12});theta=np.array([fit.x])
        if evaluate([0])[0]<fit.fun:theta=np.array([0.])
    else:
        opts=[minimize(lambda th:evaluate(th)[0],s,bounds=[(0,3),(0,3)],method='L-BFGS-B',options={'ftol':1e-13,'gtol':1e-8}) for s in ([.05,.04],[.12,.01],[.01,.12],[.0,.1],[.1,0.])]
        fit=min(opts,key=lambda z:z.fun);theta=fit.x
    _,beta,cb=evaluate(theta);se=np.sqrt(np.diag(cb));mu=beta[0];s=se[0];df=(len(set(groups))-p if Z is not None else n-p)
    return dict(n=n,clusters=len(set(groups)) if Z is not None else None,estimate=py(mu),se=py(s),lo=py(mu-1.96*s),hi=py(mu+1.96*s),t_lo=py(mu-t.ppf(.975,df)*s),t_hi=py(mu+t.ppf(.975,df)*s),prediction_lo=py(mu-1.96*np.sqrt(sum(theta)+s*s)),prediction_hi=py(mu+1.96*np.sqrt(sum(theta)+s*s)),variances=list(map(float,theta)),beta=list(map(float,beta)),beta_se=list(map(float,se)),df=df,converged=bool(fit.success))
def fixed(y,v):
    y=np.asarray(y,float);v=np.asarray(v,float);w=1/v;mu=np.average(y,weights=w);se=1/np.sqrt(w.sum());q=np.sum(w*(y-mu)**2);df=len(y)-1
    return dict(estimate=py(mu),se=py(se),lo=py(mu-1.96*se),hi=py(mu+1.96*se),Q=py(q),df=df,p=py(chi2.sf(q,df)),I2_Q=py(max(0,(q-df)/q)*100),typical_variance=py(df/(w.sum()-(w*w).sum()/w.sum())))
ck('56 public rows',len(d)==56);ck('11 public districts',d.district.nunique()==11);ck('Unique public study identifiers',d.study.is_unique);ck('Unique school within district',not d.duplicated(['district','school']).any());ck('Finite effects and positive variances',np.isfinite(d[['yi','vi']]).all().all() and (d.vi>0).all());ck('Public study years',d.year.min()==1976 and d.year.max()==2000)
f=fixed(d.yi,d.vi); a=reml(d.yi,d.vi); m=reml(d.yi,d.vi,d.district)
a['I2_REML']=100*a['variances'][0]/(a['variances'][0]+f['typical_variance']);m['icc']=m['variances'][0]/sum(m['variances'])
ck('Published Q benchmark',abs(f['Q']-578.864)<.002,f['Q']);ck('Published two-level REML mean',abs(a['estimate']-.128)<.001,a['estimate']);ck('Published nested REML mean',abs(m['estimate']-.185)<.001,m['estimate']);ck('Published nested district variance',abs(m['variances'][0]-.065)<.001,m['variances'][0]);ck('Published nested school variance',abs(m['variances'][1]-.033)<.001,m['variances'][1]);ck('Published nested SE',abs(m['se']-.085)<.001,m['se']);ck('Optimizers converged',a['converged'] and m['converged'])
mod=reml(d.yi,d.vi,d.district,np.column_stack([np.ones(len(d)),(d.year-d.year.mean())/10]))
loo=[]
for g in sorted(d.district.unique()):
    s=d[d.district!=g]; r=reml(s.yi,s.vi,s.district)
    loo.append(dict(excluded_district=int(g),n=len(s),estimate=r['estimate'],lo=r['lo'],hi=r['hi'],converged=r['converged']))
loo=pd.DataFrame(loo);loo.to_csv(O/'public_leave_one_district.csv',index=False);ck('All 11 leave-one-district fits converge',len(loo)==11 and loo.converged.all())
d2=d.assign(se=np.sqrt(d.vi),lo=d.yi-1.96*np.sqrt(d.vi),hi=d.yi+1.96*np.sqrt(d.vi));d2.to_csv(O/'public_effects_intervals.csv',index=False)
groups=d.groupby('district').agg(n=('yi','size'),mean=('yi','mean'),minimum=('yi','min'),maximum=('yi','max')).reset_index()
groups.to_csv(O/'public_district_descriptives.csv',index=False)
# Simulated screening and extraction; no records correspond to public observations.
search=pd.read_csv(D/'mock_search_records.csv');s=pd.read_csv(D/'mock_title_abstract.csv');ft=pd.read_csv(D/'mock_full_text.csv');e=pd.read_csv(D/'mock_extraction.csv');qa=pd.read_csv(D/'mock_quality_appraisal.csv');dual=pd.read_csv(D/'mock_extraction_dual.csv')
def agreement(x):
    ar=x.reviewer_a=='Include';br=x.reviewer_b=='Include';obs=(ar==br).mean();expected=ar.mean()*br.mean()+(1-ar.mean())*(1-br.mean())
    return dict(n=len(x),agreement=py(obs),kappa=py((obs-expected)/(1-expected)),disagreements=int((ar!=br).sum()),matrix={'both_include':int((ar&br).sum()),'a_include_b_exclude':int((ar&~br).sum()),'a_exclude_b_include':int((~ar&br).sum()),'both_exclude':int((~ar&~br).sum())})
ck('Mock record IDs unique',search.record_id.is_unique)
ck('Mock deduplication reconciles',len(search)==300 and search.duplicate.sum()==40 and search.loc[~search.duplicate,'canonical_id'].is_unique)
ck('Every duplicate links to canonical record',set(search.loc[search.duplicate,'duplicate_of']).issubset(set(search.loc[~search.duplicate,'record_id'])))
ck('Screening records exactly deduped corpus',set(s.canonical_id)==set(search.loc[~search.duplicate,'canonical_id']) and s.canonical_id.is_unique)
ck('Full texts match title/abstract adjudication',set(ft.canonical_id)==set(s.loc[s.adjudicated=='Include','canonical_id']))
ck('Extraction rows match full-text inclusions',set(e.canonical_id)==set(ft.loc[ft.adjudicated=='Include','canonical_id']))
ck('Quality appraisal one per eligible mock study',qa.canonical_id.is_unique and set(qa.canonical_id)==set(e.canonical_id))
ck('Dual extraction covers six fields per study',len(dual)==len(e)*6 and not dual.duplicated(['canonical_id','field']).any())
ck('Extraction adjudications match canonical packet',all((pd.isna(r.adjudicated_value) and pd.isna(e.set_index('canonical_id').loc[r.canonical_id,r.field])) or r.adjudicated_value==e.set_index('canonical_id').loc[r.canonical_id,r.field] for r in dual.itertuples()))
z=e[e.extraction_status=='Complete'].copy(); ck('Four incomplete mock estimates excluded',len(e)==36 and len(z)==32 and e.mean_t.isna().sum()==4);ck('Positive SDs and sample sizes',min(z.sd_t.min(),z.sd_c.min())>0 and min(z.n_t.min(),z.n_c.min())>1)
df=z.n_t+z.n_c-2; sp=np.sqrt(((z.n_t-1)*z.sd_t**2+(z.n_c-1)*z.sd_c**2)/df);J=1-3/(4*df-1);g=J*(z.mean_t-z.mean_c)/sp;v=J**2*(1/z.n_t+1/z.n_c)+g**2/(2*df)
z=z.assign(yi=g,vi=v,lo=g-1.96*np.sqrt(v),hi=g+1.96*np.sqrt(v));z.to_csv(O/'mock_effects.csv',index=False)
ck('Mock computed effects finite',np.isfinite(z[['yi','vi']]).all().all() and (z.vi>0).all())
synthetic_models={}
for name,sub in [('All complete',z),('Randomized only',z[z.design=='Randomized']),('Lower concern only',z[z.quality_flag=='Lower concern'])]:
    r=reml(sub.yi,sub.vi); fx=fixed(sub.yi,sub.vi);r['I2_REML']=100*r['variances'][0]/(r['variances'][0]+fx['typical_variance']);synthetic_models[name]=r
ck('Mock model fits converge',all(r['converged'] for r in synthetic_models.values()))
flow={'identified':len(search),'duplicates':int(search.duplicate.sum()),'screened':len(s),'title_excluded':int((s.adjudicated=='Exclude').sum()),'full_text':len(ft),'full_text_excluded':int((ft.adjudicated=='Exclude').sum()),'included_qualitative':len(e),'missing_effect':int((e.extraction_status=='Incomplete').sum()),'quantitative':len(z)}
ck('PRISMA-style mock flow balances',flow['identified']-flow['duplicates']==flow['screened'] and flow['screened']-flow['title_excluded']==flow['full_text'] and flow['full_text']-flow['full_text_excluded']==flow['included_qualitative'] and flow['included_qualitative']-flow['missing_effect']==flow['quantitative'])
summary={'public':{'fixed':f,'two_level':a,'nested':m,'year_moderator':mod,'year_slope_per_decade':mod['beta'][1],'year_slope_se':mod['beta_se'][1],'loo_min':float(loo.estimate.min()),'loo_max':float(loo.estimate.max())},'mock':{'flow':flow,'title_agreement':agreement(s),'fulltext_agreement':agreement(ft),'exclusion_reasons':ft[ft.adjudicated=='Exclude'].reason.value_counts().to_dict(),'extraction_discrepancies':int(dual.discrepancy.sum()),'extraction_fields':len(dual),'quality_counts':qa.training_flag.value_counts().to_dict(),'models':synthetic_models},'qa':checks,'environment':{'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__}}
(O/'results.json').write_text(json.dumps(summary,indent=2,allow_nan=False));pd.DataFrame(checks).to_csv(O/'validation_checks.csv',index=False)
# Publication-ready diagnostic plots, also used in standalone dashboard.
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#20314a','xtick.color':'#334155','ytick.color':'#334155','axes.titlecolor':'#152a47'})
def save(fig,name): fig.savefig(O/name,dpi=160,bbox_inches='tight',facecolor='white');plt.close(fig)
fig,ax=plt.subplots(figsize=(9,4.8));labels=['Fixed-effect (diagnostic)','Two-level REML (independence)','Three-level REML (district model)','Three-level: t(10) CI sensitivity'];vals=[f,a,m,dict(estimate=m['estimate'],lo=m['t_lo'],hi=m['t_hi'])]
for i,(label,r) in enumerate(zip(labels,vals)):
    ax.errorbar(r['estimate'],i,xerr=[[r['estimate']-r['lo']],[r['hi']-r['estimate']]],fmt='o',color='#0f766e' if i>=2 else '#64748b',capsize=4)
ax.axvline(0,color='#94a3b8',ls='--');ax.set_yticks(range(4),labels);ax.invert_yaxis();ax.set_xlabel('Standardized mean difference (95% confidence interval)');ax.grid(axis='x',alpha=.18);ax.set_title('Accounting for clustering changes the estimate and uncertainty',loc='left',weight='bold');save(fig,'public_model_comparison.png')
fig,ax=plt.subplots(figsize=(9,6)); y=np.arange(len(loo));ax.errorbar(loo.estimate,y,xerr=[loo.estimate-loo.lo,loo.hi-loo.estimate],fmt='o',capsize=3,color='#0f766e');ax.axvline(m['estimate'],color='#0f766e',ls='--',label='All districts');ax.axvline(0,color='#94a3b8',ls=':');ax.set_yticks(y,[f'Omit district {x}' for x in loo.excluded_district]);ax.invert_yaxis();ax.set_xlabel('Nested REML estimate and 95% normal CI');ax.legend(frameon=False);ax.grid(axis='x',alpha=.18);ax.set_title('Leave-one-district-out sensitivity',loc='left',weight='bold');save(fig,'public_sensitivity.png')
fig,ax=plt.subplots(figsize=(8,6));ax.scatter(d.yi,np.sqrt(d.vi),c=pd.Categorical(d.district).codes,cmap='tab20',s=38,alpha=.8);ax.axvline(a['estimate'],color='#0f766e',ls='--');ax.invert_yaxis();ax.set(xlabel='Standardized mean difference',ylabel='Sampling standard error',title='Funnel plot • descriptive only (district clustering)');save(fig,'public_funnel.png')
fig,ax=plt.subplots(figsize=(9,12));yp=np.arange(len(d2));colors=['#0f766e' if g%2==0 else '#526c88' for g in pd.Categorical(d2.district).codes]
for i,r in enumerate(d2.itertuples()): ax.errorbar(r.yi,i,xerr=[[r.yi-r.lo],[r.hi-r.yi]],fmt='o',color=colors[i],markersize=3,elinewidth=1)
ax.axvline(0,color='#94a3b8',ls=':');ax.axvline(m['estimate'],color='#0f766e',ls='--');ax.set_yticks(yp,[f'{r.district} / {r.school}' for r in d2.itertuples()],fontsize=7);ax.invert_yaxis();ax.set(xlabel='Standardized mean difference (95% sampling CI)',ylabel='District / school',title='Public data: 56 effect estimates');save(fig,'public_forest.png')
fig,ax=plt.subplots(figsize=(8,4));names=list(synthetic_models)
for i,name in enumerate(names):
    r=synthetic_models[name];ax.errorbar(r['estimate'],i,xerr=[[r['estimate']-r['lo']],[r['hi']-r['estimate']]],fmt='o',color='#a16207',capsize=4)
ax.set_yticks(range(len(names)),[f'{n} (k={synthetic_models[n]["n"]})' for n in names]);ax.invert_yaxis();ax.axvline(0,color='#94a3b8',ls=':');ax.set_xlabel('Hedges g (95% normal CI)');ax.set_title('SIMULATED tutoring evidence: sensitivity to eligibility and flags',loc='left');save(fig,'mock_model_comparison.png')
print(json.dumps(summary,indent=2))
