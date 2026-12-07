"""Reproduce fictional pilot. Python 3 + numpy, pandas, scipy."""
import json, numpy as np, pandas as pd
from scipy import stats, optimize
from scipy.special import expit
from pathlib import Path
root=Path(__file__).parent
rng=np.random.default_rng(20261207); n=3000;k=60
group=rng.choice(['A','B'],n,p=[.56,.44]); theta=rng.normal(0,1,n)
diff=np.linspace(-1.4,1.4,k); discr=rng.uniform(.8,1.5,k)
p=expit(theta[:,None]*discr-diff + (group=='B')[:,None]*np.array([-.8 if j in [3,17,44] else 0 for j in range(k)] + (group=='B')[:,None]*theta[:,None]*np.array([.9 if j==35 else 0 for j in range(k)])))
x=rng.binomial(1,p); score=x.sum(1)
criterion=50+7*theta+rng.normal(0,10,n); interview=np.clip(3+.65*theta+rng.normal(0,.65,n),1,5)
df=pd.DataFrame(x,columns=[f'I{j+1:02}' for j in range(k)])
df.insert(0,'candidate_id',[f'P{i+1:04}' for i in range(n)]);df['audit_group']=group;df['score']=score;df['criterion']=criterion.round(3);df['interview']=interview.round(3)
df.to_csv(root/'candidates.csv',index=False)
def alpha(a): return a.shape[1]/(a.shape[1]-1)*(1-a.var(axis=0,ddof=1).sum()/a.sum(1).var(ddof=1))
def logistic(X,y):
 def f(b):
  z=X@b;return np.logaddexp(0,z).sum()-y@z
 fit=optimize.minimize(f,np.zeros(X.shape[1]),jac=lambda b:X.T@(expit(X@b)-y),method='BFGS')
 b=fit.x; prob=expit(X@b); cov=np.linalg.pinv(X.T@((prob*(1-prob))[:,None]*X)); se=np.sqrt(np.diag(cov))
 return b,se,fit.success
# two-parameter logistic approximation, using standardized observed rest score as ability proxy, not full latent IRT.
items=[]
for j in range(k):
 rest=score-x[:,j]; z=(rest-rest.mean())/rest.std(); X=np.column_stack([np.ones(n),z]); b,se,ok=logistic(X,x[:,j])
 X2=np.column_stack([X,(group=='B').astype(int)]); c,s,ok2=logistic(X2,x[:,j])
 X3=np.column_stack([X2,z*(group=='B')]); d,se3,ok3=logistic(X3,x[:,j])
 items.append(dict(nonuniform_or=float(np.exp(d[3])),nonuniform_p=float(min(1,2*stats.norm.sf(abs(d[3]/se3[3]))*2*k)),item=f'I{j+1:02}',difficulty=float(x[:,j].mean()),discrimination=float(stats.pearsonr(x[:,j],rest).statistic),alpha_without=float(alpha(np.delete(x,j,axis=1))),proxy_slope=float(b[1]),proxy_location=float(-b[0]/b[1]),dif_or=float(np.exp(c[2])),dif_p=float(2*stats.norm.sf(abs(c[2]/s[2]))),converged=bool(ok and ok2)))
# Marginal maximum-likelihood 2PL using 25 fixed Gaussian quadrature nodes.
from scipy.special import logsumexp
nodes, weights=np.polynomial.hermite.hermgauss(25); nodes=nodes*np.sqrt(2); weights=weights/np.sqrt(np.pi)
a=np.ones(k); intercept=np.zeros(k)
for iteration in range(80):
 z=nodes[:,None]*a+intercept
 lp=x@z.T-np.logaddexp(0,z).sum(1)[None,:]+np.log(weights)
 post=np.exp(lp-logsumexp(lp,axis=1)[:,None]); total=post.sum(0); successes=post.T@x
 old=np.r_[a,intercept]
 for j in range(k):
  def f(q):
   z=q[0]+q[1]*nodes
   return (total*np.logaddexp(0,z)-successes[:,j]*z).sum()
  fit=optimize.minimize(f,[intercept[j],a[j]],method='L-BFGS-B',bounds=[(-5,5),(.1,4)])
  intercept[j],a[j]=fit.x
 if np.max(np.abs(np.r_[a,intercept]-old))<1e-4: break
for j,it in enumerate(items):
 it['irt_a']=float(a[j]);it['irt_b']=float(-intercept[j]/a[j]);it['dif_adjusted_p']=min(1,it['dif_p']*2*k)
# exploratory principal-axis factor approximation: reduced correlation diagonal uses squared multiple correlations.
R=np.corrcoef(x,rowvar=False); reduced=R.copy();np.fill_diagonal(reduced,1-1/np.diag(np.linalg.inv(R)))
eig,v=np.linalg.eigh(reduced); order=np.argsort(eig)[::-1];eig=eig[order];v=v[:,order];load=v[:,0]*np.sqrt(max(eig[0],0))
# split holdout criterion model
idx=rng.permutation(n); train,test=idx[:2000],idx[2000:]
X=np.column_stack([np.ones(n),score,interview]); coef=np.linalg.lstsq(X[train],criterion[train],rcond=None)[0]; pred=X[test]@coef
r=stats.pearsonr(score,criterion); ci=r.confidence_interval(); t=stats.ttest_ind(score[group=='A'],score[group=='B'],equal_var=False)
# modified Angoff fictional panel ratings (8 SMEs x 24 items).
ang=np.clip(rng.normal(.63-.14*diff,(.09),size=(15,k)),.05,.98)
pd.DataFrame(ang,columns=df.columns[1:k+1]).to_csv(root/'angoff.csv',index_label='fictional_sme')
# rater scores: 60 cases, two independently noisy ratings, then simulated recalibration
latent=rng.integers(1,6,120); ratings=np.column_stack([np.clip(latent+rng.integers(-1,2,120),1,5),np.clip(latent+rng.integers(-1,2,120),1,5)])
def kappa(a):
 w=np.square(np.arange(5)[:,None]-np.arange(5)[None,:])/16
 obs=np.zeros((5,5))
 for i,j in a:obs[i-1,j-1]+=1
 obs/=len(a); expected=np.outer(obs.sum(1),obs.sum(0));return 1-(w*obs).sum()/(w*expected).sum()
pd.DataFrame(ratings,columns=['rater_1','rater_2']).to_csv(root/'rater_calibration.csv',index_label='case')
# Separate continuous 12-indicator construct study, three correlated factors; genuine ML CFA.
cov=np.full((3,3),.35);np.fill_diagonal(cov,1)
fac=rng.multivariate_normal(np.zeros(3),cov,n)
ind=np.column_stack([.75*fac[:,i//4]+rng.normal(0,.65,n) for i in range(12)])
pd.DataFrame(ind,columns=[f'C{i+1:02}' for i in range(12)]).to_csv(root/'construct_indicators.csv',index=False)
S=np.cov(ind[:1500],rowvar=False); H=np.cov(ind[1500:],rowvar=False)
def sigma(q):
 L=np.zeros((12,3));L[np.arange(12),np.arange(12)//4]=q[:12]
 # Cholesky parametrization ensures factor correlation matrix is PD.
 F=np.array([[1,0,0],[q[24],1,0],[q[25],q[26],1]]);F=F@F.T; F=F/np.sqrt(np.outer(np.diag(F),np.diag(F)))
 return L@F@L.T+np.diag(np.exp(q[12:24]))
def discrepancy(A,B):
 return np.linalg.slogdet(B)[1]+np.trace(np.linalg.solve(B,A))-np.linalg.slogdet(A)[1]-len(A)
fit=optimize.minimize(lambda q:discrepancy(S,sigma(q)),np.r_[np.full(12,.7),np.full(12,-.8),.3,.3,.3],method='L-BFGS-B')
M=sigma(fit.x);chisq=1499*discrepancy(S,M); dfc=78-27; null=1499*discrepancy(S,np.diag(np.diag(S)));dfnull=66
cfa=dict(converged=bool(fit.success),training_chisq=float(chisq),holdout_discrepancy=float(discrepancy(H,M)),df=dfc,rmsea=float(np.sqrt(max((chisq-dfc)/(dfc*1499),0))),cfi=float(1-max(chisq-dfc,0)/max(null-dfnull,chisq-dfc,1e-10)),srmr=float(np.sqrt(np.mean(((S-M)/np.sqrt(np.outer(np.diag(S),np.diag(S))))[np.tril_indices(12)]**2))),holdout_srmr=float(np.sqrt(np.mean(((H-M)/np.sqrt(np.outer(np.diag(H),np.diag(H))))[np.tril_indices(12)]**2))))
# Exploratory factor extraction on development sample (principal axis, 3 factors, varimax).
R2=np.corrcoef(ind[:1500],rowvar=False); np.fill_diagonal(R2,1-1/np.diag(np.linalg.inv(R2))); ev,vec=np.linalg.eigh(R2); L=vec[:,-3:]*np.sqrt(ev[-3:]);rot=np.eye(3)
for _ in range(50):
 P=L@rot;u,_,v=np.linalg.svd(L.T@(P**3-P@np.diag(np.diag(P.T@P))/12));rot=u@v
efa=(L@rot).tolist()
# Round two panel estimates and paired post-calibration exercise.
ang2=np.clip(.65*ang+.35*ang.mean(0)+rng.normal(0,.025,ang.shape),.05,.98)
pd.DataFrame(ang2,columns=df.columns[1:k+1]).to_csv(root/'angoff_round2.csv',index_label='fictional_sme')
post=np.column_stack([np.clip(latent+rng.choice([-1,0,1],120,p=[.12,.76,.12]),1,5),np.clip(latent+rng.choice([-1,0,1],120,p=[.12,.76,.12]),1,5)])
pd.DataFrame(np.column_stack([ratings,post]),columns=['pre_r1','pre_r2','post_r1','post_r2']).to_csv(root/'rater_calibration.csv',index_label='case')
info=[]
for th in np.linspace(-4,4,81):
 pr=expit(th*a+intercept); inf=float(np.sum(a*a*pr*(1-pr)));info.append([float(th),inf,1/np.sqrt(inf)])
# Fit: observed item-pair residuals under fitted unidimensional model, not formal omnibus fit test.
P=expit(nodes[:,None]*a+intercept); model=(P.T*weights)@P; observed=x.T@x/n; resid=(observed-model)[np.triu_indices(k,1)]
# Content review and synthetic SME tasks, rated independently.
essential=rng.binomial(1,.82,(15,k)); relevance=rng.choice([1,2,3,4],(15,k),p=[.03,.07,.38,.52]); content=[dict(item=f'I{j+1:02}',cvr=float(2*essential[:,j].mean()-1),cvi=float((relevance[:,j]>=3).mean())) for j in range(k)]
pd.DataFrame(np.column_stack([essential,relevance]),columns=[f'Essential_{j+1:02}' for j in range(k)]+[f'Relevance_{j+1:02}' for j in range(k)]).to_csv(root/'sme_content_ratings.csv',index=False)
taskratings=rng.integers(3,6,(15,30)); pd.DataFrame(taskratings,columns=[f'T{j+1:02}' for j in range(30)]).to_csv(root/'sme_task_ratings.csv',index=False)
cut=int(round(ang2.sum(1).mean())); counts={g:np.bincount(score[group==g],minlength=k+1).tolist() for g in ['A','B']}
def fairness(c,sc=score):
 a0=int(((group=='A')&(sc>=c)).sum());na=int((group=='A').sum());b0=int(((group=='B')&(sc>=c)).sum());nb=int((group=='B').sum())
 ci=[]
 for v,m in [(a0,na),(b0,nb)]: ci.append(list(stats.binomtest(v,m).proportion_ci(method='wilson')))
 pval=stats.fisher_exact([[a0,na-a0],[b0,nb-b0]]).pvalue
 return dict(cut=c,a=a0,b=b0,na=na,nb=nb,rate_a=a0/na,rate_b=b0/nb,ci=ci,fisher_p=float(pval),ratio=min(a0/na,b0/nb)/max(a0/na,b0/nb) if max(a0/na,b0/nb)>0 else None)
f0=fairness(cut); flagged_ids=[j for j,it in enumerate(items) if it['dif_adjusted_p']<.05 or it['nonuniform_p']<.05]; alt=score-x[:,flagged_ids].sum(1); f1=fairness(round(cut*(k-len(flagged_ids))/k),alt)
result=dict(cfa=cfa,efa=efa,info=info,irt_pair_rmse=float(np.sqrt(np.mean(resid**2))),angoff_round2=float(ang2.sum(1).mean()),angoff_round2_sd=float(ang2.sum(1).std(ddof=1)),angoff_ci=[float(v) for v in stats.t.interval(.95,14,loc=ang2.sum(1).mean(),scale=stats.sem(ang2.sum(1)))],post_kappa=float(kappa(post)),post_exact=float((post[:,0]==post[:,1]).mean()),content=content,taskmeans=taskratings.mean(0).tolist(),fairness=f0,alternative=f1,flagged_ids=[i+1 for i in flagged_ids],irt_iterations=iteration+1,n=n,k=k,alpha=float(alpha(x)),mean=float(score.mean()),sd=float(score.std(ddof=1)),sem=float(score.std(ddof=1)*np.sqrt(1-alpha(x))),criterion_r=float(r.statistic),criterion_ci=[float(ci.low),float(ci.high)],welch_t=float(t.statistic),welch_p=float(t.pvalue),holdout_rmse=float(np.sqrt(np.mean((pred-criterion[test])**2))),holdout_r2=float(1-((pred-criterion[test])**2).sum()/((criterion[test]-criterion[test].mean())**2).sum()),coef=coef.tolist(),factor_eigen=eig[:6].tolist(),loadings=load.tolist(),angoff=float(ang.sum(1).mean()),angoff_sd=float(ang.sum(1).std(ddof=1)),panel_totals=ang.sum(1).tolist(),kappa=float(kappa(ratings)),exact_agreement=float((ratings[:,0]==ratings[:,1]).mean()),items=items,counts={g:np.bincount(score[group==g],minlength=k+1).tolist() for g in ['A','B']})
(root/'results.json').write_text(json.dumps(result,indent=2))
(root/'results.js').write_text('const DATA='+json.dumps(result)+';')
assert sum(sum(v) for v in result['counts'].values())==n and len(items)==k and 0<=result['alpha']<=1
print({k:v for k,v in result.items() if k not in ['items','counts','loadings','panel_totals']})
