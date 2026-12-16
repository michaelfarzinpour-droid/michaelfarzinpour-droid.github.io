"""Version 2.0 additional public-data analyses. Executed Python; R replication companion separate."""
from pathlib import Path
import numpy as np,pandas as pd,json
from scipy.optimize import minimize_scalar
from scipy.linalg import cholesky,solve_triangular
from scipy.stats import t,norm,chi2
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'data';O=ROOT/'outputs';V=O/'v2';V.mkdir(exist_ok=True)
base=json.loads((O/'results.json').read_text());checks=[]
def ck(name,condition,detail=''):
    checks.append(dict(check=name,passed=bool(condition),detail=str(detail)))
    if not condition: raise AssertionError(name)
def reml(y,v,X=None):
    y=np.asarray(y,float);v=np.asarray(v,float);n=len(y);X=np.ones((n,1)) if X is None else np.asarray(X,float);p=X.shape[1]
    def prof(tau):
        w=1/(v+tau); B=np.linalg.inv(X.T@(w[:,None]*X));b=B@(X.T@(w*y));res=y-X@b; obj=.5*(np.log(v+tau).sum()+np.linalg.slogdet(np.linalg.inv(B))[1]+np.sum(w*res**2))
        return obj,b,B,w,res
    z=minimize_scalar(lambda x:prof(x)[0],bounds=(0,3),method='bounded',options={'xatol':1e-12});tau=0 if prof(0)[0]<z.fun else z.x
    ll,b,B,w,res=prof(tau);se=np.sqrt(np.diag(B)); q=np.sum(w*res**2);hksj_scale=q/(n-p); hkse=se*np.sqrt(hksj_scale); m_hkse=se*np.sqrt(max(1,hksj_scale))
    return dict(n=n,p=p,tau2=float(tau),beta=b.tolist(),se=se.tolist(),normal_lo=(b-1.96*se).tolist(),normal_hi=(b+1.96*se).tolist(),hksj_lo=(b-t.ppf(.975,n-p)*hkse).tolist(),hksj_hi=(b+t.ppf(.975,n-p)*hkse).tolist(),modified_hk_lo=(b-t.ppf(.975,n-p)*m_hkse).tolist(),modified_hk_hi=(b+t.ppf(.975,n-p)*m_hkse).tolist(),hksj_scale=float(hksj_scale),converged=bool(z.success))
def robust(y,C,X,groups):
    """GLS with cluster-block covariance; whiten to OLS then CR2 under working covariance.
    For each contrast c, Satterthwaite df via quadratic-form moment matching.
    Assumes independent clusters; plug-in estimated working V treated as fixed.
    """
    y=np.asarray(y,float);X=np.asarray(X,float);g=np.asarray(groups);n=len(y);p=X.shape[1]
    L=cholesky(C,lower=True);Z=solve_triangular(L,X,lower=True);z=solve_triangular(L,y,lower=True)
    B=np.linalg.inv(Z.T@Z);b=B@(Z.T@z);H=Z@B@Z.T;R=np.eye(n)-H;e=R@z
    scores=[];vectors=[[] for _ in range(p)];leverage=[]
    for j in np.unique(g):
        ix=np.where(g==j)[0];Rj=R[np.ix_(ix,ix)];val,vec=np.linalg.eigh(Rj)
        if np.min(val)<=1e-10:raise ValueError('Singular CR2 correction')
        A=(vec*(val**(-.5)))@vec.T
        scores.append(B@Z[ix].T@A@e[ix])
        for k in range(p):
            vectors[k].append(R[:,ix]@A@Z[ix]@B[:,k])
        leverage.append({'group':str(j),'observations':int(len(ix)),'hat_trace':float(np.trace(H[np.ix_(ix,ix)]))})
    scores=np.array(scores).T;cov=scores@scores.T;se=np.sqrt(np.diag(cov));dfs=[]
    for vs in vectors:
        G=np.array(vs)@np.array(vs).T
        dfs.append(np.trace(G)**2/np.sum(G**2))
    dfs=np.asarray(dfs);crit=t.ppf(.975,dfs)
    return {'estimate':b.tolist(),'se':se.tolist(),'df':dfs.tolist(),'p':(2*t.sf(np.abs(b/se),dfs)).tolist(),'lo':(b-crit*se).tolist(),'hi':(b+crit*se).tolist(),'leverage':leverage}
# Public calendar cluster robust benchmark.
d=pd.read_csv(D/'public_school_calendar.csv');n=base['public']['nested'];v_d,v_s=n['variances'];cl=d.district.values;C=np.diag(d.vi+v_s)+v_d*(cl[:,None]==cl[None,:]);cr=robust(d.yi,C,np.ones((len(d),1)),cl)
ck('Calendar CR2 estimate matches metafor published .1847',abs(cr['estimate'][0]-.1847)<.00015,cr['estimate'][0])
ck('Calendar CR2 SE matches published .0845',abs(cr['se'][0]-.0845)<.00015,cr['se'][0])
ck('Calendar CR2 Satterthwaite df matches published 9.86',abs(cr['df'][0]-9.86)<.015,cr['df'][0])
ck('Calendar CR2 interval matches published limits',abs(cr['lo'][0]+.0038)<.0002 and abs(cr['hi'][0]-.3733)<.0002,(cr['lo'][0],cr['hi'][0]))
ck('Calendar CR2 p-value matches published .0540',abs(cr['p'][0]-.0540)<.0002,cr['p'][0])
loo=pd.read_csv(O/'public_leave_one_district.csv'); G=len(loo); jackse=np.sqrt((G-1)/G*np.sum((loo.estimate-loo.estimate.mean())**2));jack={'estimate':n['estimate'],'se':float(jackse),'df':G-1,'lo':float(n['estimate']-t.ppf(.975,G-1)*jackse),'hi':float(n['estimate']+t.ppf(.975,G-1)*jackse),'method':'delete-one-district refit jackknife; centered at full model'}
pd.DataFrame(cr['leverage']).to_csv(V/'calendar_cluster_leverage.csv',index=False)
# Public writing-to-learn replication and extensions.
w=pd.read_csv(D/'public_writing_to_learn.csv');ck('48 writing effects and unique study IDs',len(w)==48 and w.id.is_unique);ck('Writing effects finite and variances positive',np.isfinite(w[['yi','vi']]).all().all() and (w.vi>0).all());ck('Writing treatment length missing in two rows',w.length_weeks.isna().sum()==2);ck('Writing metacognition missing in two rows',w.meta_prompt.isna().sum()==2);ck('Valid four grade categories',set(w.grade)=={1,2,3,4})
rw=reml(w.yi,w.vi);weights=1/w.vi;fixed=np.average(w.yi,weights=weights);q=np.sum(weights*(w.yi-fixed)**2);typ=(len(w)-1)/(weights.sum()-np.sum(weights**2)/weights.sum());i2=100*rw['tau2']/(rw['tau2']+typ);rw.update(Q=float(q),I2=float(i2),fixed=float(fixed),PI=[float(rw['beta'][0]-t.ppf(.975,47)*np.sqrt(rw['tau2']+rw['se'][0]**2)),float(rw['beta'][0]+t.ppf(.975,47)*np.sqrt(rw['tau2']+rw['se'][0]**2))])
ck('Writing REML benchmark .2219',abs(rw['beta'][0]-.2219)<.00015,rw['beta'][0]);ck('Writing REML tau2 benchmark .0499',abs(rw['tau2']-.0499)<.00015,rw['tau2']);ck('Writing Q benchmark 107.1061',abs(q-107.1061)<.0002,q)
X=np.column_stack([np.ones(len(w)),*(w.grade==i for i in [2,3,4])]);grade=reml(w.yi,w.vi,X)
ck('Writing grade model benchmark intercept .2639',abs(grade['beta'][0]-.2639)<.00015,grade['beta'][0]);ck('Writing grade 2 coefficient benchmark -.3727',abs(grade['beta'][1]+.3727)<.00015,grade['beta'][1])
# Omnibus test under normal GLS
vg=np.diag(w.vi+grade['tau2']);cov=np.linalg.inv(X.T@np.linalg.solve(vg,X));b=np.asarray(grade['beta'][1:]);qm=b@np.linalg.solve(cov[1:,1:],b);grade.update(QM=float(qm),p_omnibus=float(chi2.sf(qm,3)))
ck('Writing grade omnibus QM benchmark 5.9748',abs(qm-5.9748)<.0002,qm)
wl=w.dropna(subset=['length_weeks']);XL=np.column_stack([np.ones(len(wl)),wl.length_weeks]);length=reml(wl.yi,wl.vi,XL);ck('Length coefficient benchmark .0149',abs(length['beta'][1]-.0149)<.00015,length['beta'][1]);ck('Length residual tau2 benchmark .0441',abs(length['tau2']-.0441)<.00015,length['tau2'])
wr=robust(w.yi,np.diag(w.vi+rw['tau2']),np.ones((len(w),1)),w.id);lc=robust(wl.yi,np.diag(wl.vi+length['tau2']),XL,wl.id)
ck('Writing intercept CR2 SE and df benchmark',abs(wr['se'][0]-.0460)<.00015 and abs(wr['df'][0]-41.04)<.025,(wr['se'][0],wr['df'][0]))
ck('Writing length CR2 slope SE and df benchmark',abs(lc['se'][1]-.0059)<.00015 and abs(lc['df'][1]-19.16)<.025,(lc['se'][1],lc['df'][1]))
# Publication-level proxy, since authors repeat: cluster by author-year purely as sensitivity, not confirmed dependence.
proxy=w.author_group.astype(str)+'_'+w.year.astype(str);wp=robust(w.yi,np.diag(w.vi+rw['tau2']),np.ones((len(w),1)),proxy);ck('Writing proxy clusters 45',proxy.nunique()==45,proxy.nunique())
# Include college studies for published reproduction; K-12 sensitivity not a newly defined review.
k12=w[w.grade<4];rk=reml(k12.yi,k12.vi);mc=w.dropna(subset=['meta_prompt']);meta=reml(mc.yi,mc.vi,np.column_stack([np.ones(len(mc)),mc.meta_prompt]));joint=w.dropna(subset=['meta_prompt','length_weeks']);both=reml(joint.yi,joint.vi,np.column_stack([np.ones(len(joint)),joint.length_weeks,joint.meta_prompt]))
# Sensitivity leave-one-effect-out; one row per observed effect, not independent cluster deletion.
l=[]
for j in w.id:
    ss=w[w.id!=j];res=reml(ss.yi,ss.vi);l.append({'omitted_id':int(j),'estimate':res['beta'][0],'lo':res['normal_lo'][0],'hi':res['normal_hi'][0]})
pd.DataFrame(l).to_csv(V/'writing_leave_one_effect.csv',index=False)
summary={ 'calendar_cr2':cr,'calendar_jackknife':jack,'writing':{'reml':rw,'grade':grade,'length':length,'CR2':wr,'length_CR2':lc,'author_year_proxy_CR2':wp,'k12_only':rk,'meta_prompt':meta,'length_meta_joint':both,'loo_min':min(a['estimate'] for a in l),'loo_max':max(a['estimate'] for a in l),'grade_counts':{str(k):int(v) for k,v in w.grade.value_counts().sort_index().items()},'length_missing':int(w.length_weeks.isna().sum()),'meta_missing':int(w.meta_prompt.isna().sum()),'proxy_clusters':int(proxy.nunique())},'qa':checks}
(V/'advanced_results.json').write_text(json.dumps(summary,indent=2,allow_nan=False));pd.DataFrame(checks).to_csv(V/'advanced_validation.csv',index=False)
# Figures
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(9,4));rows=[('Nested REML normal CI',n['estimate'],n['lo'],n['hi']),('CR2 Satterthwaite',cr['estimate'][0],cr['lo'][0],cr['hi'][0]),('Delete-district jackknife',jack['estimate'],jack['lo'],jack['hi'])]
for i,(lab,mu,lo,hi) in enumerate(rows):ax.errorbar(mu,i,xerr=[[mu-lo],[hi-mu]],fmt='o',color='#087d78' if i else '#64748b',capsize=4)
ax.set_yticks(range(3),[x[0] for x in rows]);ax.invert_yaxis();ax.axvline(0,color='#6b7280',ls='--');ax.set_xlabel('Standardized mean difference (95% CI)');ax.set_title('School calendars: model-based versus cluster-sensitive inference',loc='left',weight='bold');ax.grid(axis='x',alpha=.2);fig.savefig(V/'calendar_cr2.png',bbox_inches='tight',dpi=160);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,4.8)); rows=[('All 48 effects · normal',rw['beta'][0],rw['normal_lo'][0],rw['normal_hi'][0]),('All effects · HKSJ',rw['beta'][0],rw['hksj_lo'][0],rw['hksj_hi'][0]),('All effects · CR2 (effect IDs)',wr['estimate'][0],wr['lo'][0],wr['hi'][0]),('All effects · author/year proxy CR2',wp['estimate'][0],wp['lo'][0],wp['hi'][0]),(f'K–12 subset (n={rk["n"]}) · normal',rk['beta'][0],rk['normal_lo'][0],rk['normal_hi'][0])]
for j,(lab,mu,lo,hi) in enumerate(rows):ax.errorbar(mu,j,xerr=[[mu-lo],[hi-mu]],fmt='o',capsize=4,color='#087d78')
ax.set_yticks(range(len(rows)),[x[0] for x in rows]);ax.invert_yaxis();ax.axvline(0,color='#94a3b8',ls='--');ax.grid(axis='x',alpha=.2);ax.set_xlabel('Standardized mean difference (95% CI)');ax.set_title('Writing-to-learn: sensitivity to inference and scope',loc='left',weight='bold');fig.savefig(V/'writing_models.png',bbox_inches='tight',dpi=160);plt.close(fig)
fig,ax=plt.subplots(figsize=(8,5));ax.scatter(wl.length_weeks,wl.yi,s=18+2/np.sqrt(wl.vi),c='#508d8b',alpha=.75);xx=np.linspace(wl.length_weeks.min(),wl.length_weeks.max(),100);ax.plot(xx,length['beta'][0]+length['beta'][1]*xx,color='#132e43',lw=2);ax.axhline(0,color='#94a3b8',ls='--');ax.set(xlabel='Treatment duration (weeks)',ylabel='Standardized mean difference',title='Writing-to-learn: exploratory duration meta-regression');fig.savefig(V/'writing_duration.png',bbox_inches='tight',dpi=160);plt.close(fig)
print('Advanced QA:',len(checks));print('Calendar CR2',cr['estimate'],cr['se'],cr['df'],cr['lo'],cr['hi'],cr['p']);print('Writing',rw['beta'],rw['normal_lo'],rw['normal_hi'],rw['tau2'],rw['I2']);print('Length',length['beta'],lc['lo'],lc['hi'],lc['df']);print('Grade',grade['QM'],grade['p_omnibus']);print('K12',rk['n'],rk['beta'])
