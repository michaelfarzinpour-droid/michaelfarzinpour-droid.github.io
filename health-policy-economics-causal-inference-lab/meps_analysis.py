"""MEPS HC-251 2023 public-use person-level analysis; Python 3, pandas, numpy, scipy.
Run: python meps_analysis.py /path/to/h251.dta
Optional: download https://meps.ahrq.gov/mepsweb/data_files/pufs/h251/h251dta.zip and unzip.
"""
import sys,json,hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t
p=Path(sys.argv[1])
cols=['PERWT23F','VARSTR','VARPSU','AGE23X','SEX','POVCAT23','INSCOV23','TOTEXP23','TOTSLF23','RTHLTH53','DLAYCA42']
raw=pd.read_stata(p,columns=cols,convert_categoricals=False)
d=raw.loc[raw.PERWT23F>0].copy().reset_index(drop=True)
w=d.PERWT23F.to_numpy()
keys=d[['VARSTR','VARPSU']].drop_duplicates().sort_values(['VARSTR','VARPSU'])
df=len(keys)-keys.VARSTR.nunique()
assert (keys.groupby('VARSTR').size()>1).all()
assert len(raw)==18919 and len(d)==18463 and abs(w.sum()-334530273)<2
def cov_scores(scores):
    # Full positive-weight design retained for domain inference; out-of-domain scores zero.
    s=pd.DataFrame(scores).assign(stratum=d.VARSTR,psu=d.VARPSU).groupby(['stratum','psu']).sum()
    out=np.zeros((scores.shape[1],scores.shape[1]))
    for _,g in s.groupby(level=0):
        z=g.to_numpy(); centered=z-z.mean(axis=0); m=len(z)
        out+=m/(m-1)*centered.T@centered
    return out
def estimate(v,se):
    c=t.ppf(.975,df)
    return dict(estimate=float(v),se=float(se),lower=float(v-c*se),upper=float(v+c*se))
def mean(y,mask):
    a=w*mask; total=a.sum(); v=(a*y).sum()/total
    se=np.sqrt(cov_scores((a*(y-v)/total)[:,None])[0,0])
    return dict(n=int(mask.sum()),weighted_population=float(total),**estimate(v,se))
adult=d.AGE23X.between(18,64).to_numpy()
delay=d.DLAYCA42.eq(1).to_numpy().astype(float)
valid_delay=d.DLAYCA42.isin([1,2]).to_numpy()
valid_health=d.RTHLTH53.between(1,5).to_numpy()
complete=adult&valid_delay&valid_health
names=['Intercept','Public only','Uninsured','Age (per 10 years)','Female','Poor/negative','Near poor','Low income','Middle income','Very good health','Good health','Fair health','Poor health']
X=np.column_stack([np.ones(len(d)),d.INSCOV23.eq(2),d.INSCOV23.eq(3),(d.AGE23X-40)/10,d.SEX.eq(2),*[d.POVCAT23.eq(x) for x in [1,2,3,4]],*[d.RTHLTH53.eq(x) for x in [2,3,4,5]]]).astype(float)
def regress(y,mask,scale=1,adjust_health=True):
    x=X if adjust_health else X[:,:9]
    terms=names if adjust_health else names[:9]
    a=w*mask; bread=np.linalg.inv(x.T@(a[:,None]*x))
    beta=bread@(x.T@(a*y)); resid=y-x@beta
    v=bread@cov_scores(x*(a*resid)[:,None])@bread
    assert np.all(np.diag(v)>=0)
    assert np.max(np.abs(x.T@(a*resid)))/(max(1,a.sum()*np.max(np.abs(y))))<1e-10
    return [dict(term=n,**estimate(b*scale,np.sqrt(v[i,i])*scale)) for i,(n,b) in enumerate(zip(terms,beta))]
group=[]
for code,label in [(1,'Any private'),(2,'Public only'),(3,'Uninsured')]:
    m=adult&d.INSCOV23.eq(code).to_numpy()
    group.append(dict(group=label,delay=mean(delay*100,m&valid_delay),expenditure=mean(d.TOTEXP23.to_numpy(),m),out_of_pocket=mean(d.TOTSLF23.to_numpy(),m)))
result=dict(year=2023,source='AHRQ MEPS HC-251 2023 Full Year Consolidated Data File',sha256=hashlib.sha256(p.read_bytes()).hexdigest(),raw_n=len(raw),positive_n=len(d),positive_weight_sum=float(w.sum()),strata=int(keys.VARSTR.nunique()),psus=len(keys),df=df,adult_n=int(adult.sum()),delay_n=int((adult&valid_delay).sum()),complete_n=int(complete.sum()),expense_complete_n=int((adult&valid_health).sum()),groups=group,delay_model=regress(delay,complete,100),expenditure_model=regress(d.TOTEXP23.to_numpy(),adult&valid_health),delay_sensitivity=regress(delay,complete,100,False),expenditure_sensitivity=regress(d.TOTEXP23.to_numpy(),adult&valid_health,1,False))
print(json.dumps(result,indent=2))
