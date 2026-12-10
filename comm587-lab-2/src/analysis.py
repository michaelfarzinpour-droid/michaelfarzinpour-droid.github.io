from pathlib import Path
import json, sqlite3
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.proportion import proportion_confint, proportions_ztest
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, brier_score_loss
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]

def main():
    out=ROOT/'outputs'; out.mkdir(exist_ok=True)
    d=pd.read_csv(ROOT/'data/anes96_media.csv')
    assert len(d)==944 and d.id.is_unique and d.TVnews.between(0,7).all() and not d.isna().any().any()
    d['daily']=(d.TVnews==7).astype(int)
    d['age_band']=pd.cut(d.age,[0,34,54,120],labels=['18–34','35–54','55+'])
    d['age10']=d.age/10
    d['college']=(d.educ>=5).astype(int)
    d['income_band']=pd.cut(d.income,[0,13,18,24],labels=['1–13','14–18','19–24'])
    groups=[]
    for band,g in d.groupby('age_band',observed=True):
        n=len(g); k=int(g.daily.sum()); lo,hi=proportion_confint(k,n,method='wilson')
        groups.append(dict(age_band=str(band),n=n,daily_count=k,daily_rate=k/n,lower=float(lo),upper=float(hi),mean_news=float(g.TVnews.mean())))
    pd.DataFrame(groups).to_csv(out/'tableau_age_summary.csv',index=False)
    d[['id','TVnews','age','age_band','educ','college','income','income_band','daily']].to_csv(out/'tableau_respondents.csv',index=False)
    lin=smf.ols('TVnews ~ age10 + college + C(income_band)',data=d).fit(cov_type='HC3')
    logit=smf.logit('daily ~ age10 + college + C(income_band)',data=d).fit(disp=False)
    ci=logit.conf_int(); orage=float(np.exp(logit.params['age10'])); orlo,orhi=np.exp(ci.loc['age10']).tolist()
    train,test=train_test_split(d,test_size=.25,random_state=587,stratify=d.daily)
    pred=smf.logit('daily ~ age10 + college + C(income_band)',data=train).fit(disp=False).predict(test)
    def table(m,exp=False):
        ci=m.conf_int(); vals=pd.DataFrame({'term':m.params.index,'estimate':m.params.values,'lower':ci.iloc[:,0].values,'upper':ci.iloc[:,1].values,'p':m.pvalues.values});
        if exp: vals[['estimate','lower','upper']]=np.exp(vals[['estimate','lower','upper']])
        return vals
    table(lin).to_csv(out/'linear_model.csv',index=False); table(logit,True).to_csv(out/'logistic_odds_ratios.csv',index=False)
    a=pd.read_csv(ROOT/'data/synthetic_message_test.csv'); assert a.id.is_unique and set(a.arm)=={'control','plain_language'} and a.converted.isin([0,1]).all()
    s=a.groupby('arm').converted.agg(['sum','count','mean']); t=s.loc['plain_language']; c=s.loc['control']; delta=float(t['mean']-c['mean']); se=float(np.sqrt(t['mean']*(1-t['mean'])/t['count']+c['mean']*(1-c['mean'])/c['count'])); z,p=proportions_ztest([t['sum'],c['sum']],[t['count'],c['count']]);
    con=sqlite3.connect(':memory:'); a.to_sql('experiment',con,index=False); q=pd.read_sql_query('SELECT arm, COUNT(*) AS n, SUM(converted) AS successes, AVG(converted*1.0) AS rate FROM experiment GROUP BY arm ORDER BY arm',con); assert np.allclose(q.rate,s['mean'].sort_index()); con.close(); q.to_csv(out/'experiment_summary.csv',index=False)
    summary={'anes_n':len(d),'daily_n':int(d.daily.sum()),'daily_rate':float(d.daily.mean()),'mean_news':float(d.TVnews.mean()),'age_groups':groups,'age_ols':float(lin.params.age10),'age_ols_ci':lin.conf_int().loc['age10'].tolist(),'age_or':orage,'age_or_ci':[orlo,orhi],'holdout_n':len(test),'auc':float(roc_auc_score(test.daily,pred)),'brier':float(brier_score_loss(test.daily,pred)),'experiment_n':len(a),'control_rate':float(c['mean']),'treatment_rate':float(t['mean']),'delta':delta,'delta_ci':[delta-1.96*se,delta+1.96*se],'p':float(p),'checks':['944 rows, unique generated IDs, valid exposure range, no missing selected fields','Synthetic binary outcomes and arm labels validated','SQLite and pandas arm rates agree']}
    (out/'summary.json').write_text(json.dumps(summary,indent=2))
    plt.figure(figsize=(7,4)); g=pd.DataFrame(groups); plt.errorbar(g.age_band,g.daily_rate*100,yerr=[(g.daily_rate-g.lower)*100,(g.upper-g.daily_rate)*100],fmt='o',capsize=5,color='#176b87'); plt.ylabel('Daily TV news exposure (%)');plt.title('1996 ANES teaching subset · unweighted');plt.ylim(0,100);plt.grid(axis='y',alpha=.2);plt.tight_layout();plt.savefig(out/'age_exposure.png',dpi=170);plt.close()
    print(json.dumps(summary,indent=2))
    return summary
if __name__=='__main__': main()
