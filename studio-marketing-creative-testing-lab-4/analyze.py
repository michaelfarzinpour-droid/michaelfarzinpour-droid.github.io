import pandas as pd,numpy as np,statsmodels.formula.api as smf,json,math
from pathlib import Path
from scipy.stats import norm,chi2
from statsmodels.stats.multitest import multipletests
P=Path(__file__).parent
r=pd.read_csv(P/'creative_responses.csv'); x=r.query("qa_status=='pass'").copy(); h=pd.read_csv(P/'campaign_holdout.csv'); a=pd.read_csv(P/'creative_assets.csv'); q=pd.read_csv(P/'qualitative_excerpts.csv')
assert len(r)==16000 and len(h)==8000 and len(a)==96 and len(q)==480
assert r.response_id.is_unique and h.participant_id.is_unique and a.asset_id.is_unique and q.excerpt_id.is_unique
assert set(r.asset_id)==set(a.asset_id) and set(q.asset_id)==set(a.asset_id)
assert r.groupby(['title','platform','duration','variant']).size().between(166,167).all()
assert h.groupby(['title','arm']).size().eq(500).all()
def contrast(df,group,first,second,outcome):
 g=df.groupby(group)[outcome].agg(['size','mean']); n0,p0=g.loc[first];n1,p1=g.loc[second];d=p1-p0;se=math.sqrt(p0*(1-p0)/n0+p1*(1-p1)/n1);return dict(n0=int(n0),n1=int(n1),p0=float(p0),p1=float(p1),diff=float(d),lo=float(d-1.96*se),hi=float(d+1.96*se),p=float(2*norm.sf(abs(d/se))) if se else 1.)
metrics={k:contrast(x,'variant','A','B',k) for k in ['attention','recall','post_intent']}; titles=[dict(title=t,**contrast(g,'variant','A','B','post_intent')) for t,g in x.groupby('title')]; adj=multipletests([t['p'] for t in titles],method='holm')[1];
for t,p in zip(titles,adj):t['holm_p']=float(p)
platform=[dict(platform=p,duration=int(d),**contrast(g,'variant','A','B','post_intent')) for (p,d),g in x.groupby(['platform','duration'])]; duration=contrast(x,'duration',15,30,'post_intent'); lift={k:contrast(h,'arm','holdout','assigned campaign',k) for k in ['awareness','simulated_watchlist_add']}
# Factorial main effects and interaction, exploratory; common crossed durations on every platform.
x['character']=(x.variant=='B').astype(int);x['long']=(x.duration==30).astype(int)
m=smf.logit('post_intent ~ character*C(platform)*long + C(title) + pre_intent + genre_fan',x).fit(disp=0); base=smf.logit('post_intent ~ character + C(platform) + long + C(title) + pre_intent + genre_fan',x).fit(disp=0); lr=2*(m.llf-base.llf);df=m.df_model-base.df_model
md=smf.logit('post_intent ~ pre_intent + genre_fan + attention + recall + emotion + clarity + C(title) + C(platform) + C(duration) + C(variant)',x).fit(disp=0);ci=md.conf_int(); drivers=[dict(term=k,odds_ratio=float(np.exp(md.params[k])),lo=float(np.exp(ci.loc[k,0])),hi=float(np.exp(ci.loc[k,1]))) for k in ['pre_intent','genre_fan','attention','recall','emotion','clarity']]
# Actual executed local rule classifier on text only; deterministic rules, not an LLM or independent human validation.
patterns={'cta':['release date','save the'],'barrier':['my concern','needs to address'],'emotion':['made me curious','more space'],'clarity':['understood the conflict','explaining why'],'hook':['caught my attention','opening about']}
q['rule_theme']=q.excerpt.apply(lambda s:next((k for k,v in patterns.items() if any(w in s.lower() for w in v)),'unclassified')); q.to_csv(P/'coding_audit.csv',index=False)
# Deliberately transparent lexical overlap with authored template; score is implementation check only.
summary=dict(n_raw=len(r),n_valid=len(x),qa=r.qa_status.value_counts().to_dict(),qa_by_arm=pd.crosstab(r.variant,r.qa_status).to_dict(orient='index'),metrics=metrics,titles=titles,platform=platform,duration=duration,lift=lift,exposure=float(h.query("arm=='assigned campaign'").exposed.mean()),sensitivity=contrast(r,'variant','A','B','post_intent'),interaction=dict(lr=float(lr),df=int(df),p=float(chi2.sf(lr,df))),drivers=drivers,coding_agreement=float((q.rule_theme==q.reference_theme).mean()),unique_excerpts=int(q.excerpt.nunique()),assets=a.to_dict('records'),qual=q.to_dict('records'))
(P/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2));pd.DataFrame(titles).to_csv(P/'title_results.csv',index=False);pd.DataFrame(platform).to_csv(P/'platform_results.csv',index=False);pd.DataFrame(drivers).to_csv(P/'driver_results.csv',index=False);print(json.dumps({k:summary[k] for k in ['n_valid','metrics','titles','lift','exposure','interaction','unique_excerpts']},indent=2))
