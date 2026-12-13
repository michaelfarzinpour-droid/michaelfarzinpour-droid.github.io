from pathlib import Path
import numpy as np,pandas as pd,sqlite3,json,statsmodels.formula.api as smf
from scipy.stats import norm
P=Path(__file__).resolve().parents[1]; D=P/'data'; D.mkdir(exist_ok=True)
rng=np.random.default_rng(42026); n=12000
sites=pd.DataFrame({'site_id':[f'S{i:02}' for i in range(1,25)],'region':np.repeat(['West','Midwest','South','Northeast'],6),'site_name':[f'Fictional Campus {i:02}' for i in range(1,25)]}); sites.to_csv(D/'sites.csv',index=False)
site=rng.integers(0,24,n); month=rng.integers(0,36,n); modality=rng.choice(['On-site','Remote','Hybrid'],n,p=[.46,.30,.24]); track=rng.choice(['IT Support','Cybersecurity','Data Engineering','Cloud','Software Engineering'],n); age=rng.choice(['18–24','25–34','35–44','45+'],n,p=[.24,.39,.23,.14]); race=rng.choice(['Black','Hispanic/Latino','White','Asian','Other / multiracial'],n,p=[.28,.26,.26,.12,.08]); gender=rng.choice(['Woman','Man','Nonbinary / another identity','Not disclosed'],n,p=[.44,.51,.025,.025]); barrier=rng.binomial(1,.35,n); prior=rng.binomial(1,.24,n); base=np.maximum(0,np.round(rng.normal(24000+11000*prior-5500*barrier,9500,n),-2)).astype(int)
# Eligible cohort; randomized coaching offer within site and enrollment month, not actual rollout.
offer=rng.binomial(1,.5,n); site_effect=rng.normal(0,.25,24)[site]; prob=lambda x:1/(1+np.exp(-x))
complete=rng.binomial(1,prob(1.15-.63*barrier+.32*prior+.24*offer+site_effect)); cert=complete*rng.binomial(1,prob(.65+.35*prior+.2*offer)); ids=[f'L{i:05}' for i in range(1,n+1)]
learner=pd.DataFrame({'learner_id':ids,'site_id':sites.site_id.to_numpy()[site],'cohort_month':month+1,'modality':modality,'track':track,'age_band':age,'race_ethnicity':race,'gender':gender,'baseline_barrier':barrier,'prior_tech_experience':prior,'baseline_annual_earnings':base,'coaching_offer':offer,'completed':complete,'credential_earned':cert}); learner.to_csv(D/'learners.csv',index=False)
# Common observation cutoff month 48; last 36 enrollment cohorts all eligible for 12mo follow-up.
rows=[]
for wave in (3,6,12):
    employed=rng.binomial(1,prob(-1.0+.95*complete+.33*cert+.32*prior-.37*barrier+.16*offer+.075*wave+site_effect)); response=rng.binomial(1,prob(2.0-.055*wave-.55*barrier+.19*employed)); earnings=np.where(employed,np.maximum(15000,np.round(rng.normal(39000+8500*cert+4500*prior+300*wave,8500,n),-2)),0); tech=employed*rng.binomial(1,prob(.15+.8*cert+.2*prior)); retained=np.where(employed,rng.binomial(1,prob(.8+.15*cert)),0)
    for col in (employed,earnings,tech,retained): pass
    frame=pd.DataFrame({'learner_id':ids,'followup_month':wave,'responded':response,'employed':np.where(response,employed,np.nan),'tech_employed':np.where(response,tech,np.nan),'annual_earnings':np.where(response,earnings,np.nan),'still_in_same_job':np.where(response & (employed==1),retained,np.nan)})
    rows.append(frame)
f=pd.concat(rows,ignore_index=True); f.to_csv(D/'followups.csv',index=False)
themes={'Schedule flexibility':'Evening options helped me attend, but shifts changed unexpectedly.','Career coaching':'Practice interviews were useful; I wanted more employer feedback.','Transportation / connectivity':'Travel or internet interruptions made attendance difficult.','Instruction and pacing':'Hands-on practice helped; some units moved too quickly.','Financial support':'Income interruptions made it difficult to stay enrolled.','Belonging and accessibility':'Peer support helped; accessible materials were uneven.'}
q=pd.DataFrame([{'excerpt_id':f'Q{i+1:03}','site_id':sites.site_id.iloc[i%24],'source_type':['Learner focus group','Staff key informant','Employer key informant'][i%3],'theme':list(themes)[(i//3)%6],'scripted_excerpt':list(themes.values())[(i//3)%6]+f' [fictional prompt variant {i//18+1}]','status':'Scripted composite; not a transcript'} for i in range(480)]); q.to_csv(D/'scripted_qualitative.csv',index=False)
# SQLite schema represents fictional CRM exports, not Salesforce access.
con=sqlite3.connect(D/'synthetic_crm.sqlite');
for name,df in [('sites',sites),('learners',learner),('followups',f),('qualitative',q)]:df.to_sql(name,con,index=False,if_exists='replace')
con.execute('CREATE UNIQUE INDEX IF NOT EXISTS learner_key ON learners(learner_id)');con.execute('CREATE UNIQUE INDEX IF NOT EXISTS followup_key ON followups(learner_id,followup_month)'); con.commit()
checks={'12,000 unique learners':len(learner)==learner.learner_id.nunique()==12000,'24 sites':len(sites)==24,'36 enrollment months':learner.cohort_month.nunique()==36,'36,000 unique person-wave rows':len(f)==36000 and not f.duplicated(['learner_id','followup_month']).any(),'site keys complete':learner.site_id.isin(sites.site_id).all(),'follow-up keys complete':f.learner_id.isin(learner.learner_id).all(),'nonrespondents have missing outcomes':f.loc[f.responded==0,['employed','annual_earnings','tech_employed','still_in_same_job']].isna().all().all(),'respondents have observed employment':f.loc[f.responded==1,'employed'].notna().all(),'credential requires completion':(learner.credential_earned<=learner.completed).all(),'tech employment subset of employment':(f.tech_employed.fillna(0)<=f.employed.fillna(0)).all(),'earnings nonnegative':f.annual_earnings.dropna().ge(0).all(),'480 scripted excerpts':len(q)==480,'retention observed only among employed respondents':f.loc[f.still_in_same_job.notna(),'employed'].eq(1).all(),'coaching allocation binary':set(learner.coaching_offer)=={0,1},'all three follow-up waves':set(f.followup_month)=={3,6,12}}
assert all(checks.values()); pd.DataFrame({'check':list(checks),'passed':list(checks.values())}).to_csv(D/'validation.csv',index=False)
wide=learner.merge(sites,on='site_id').merge(f[f.followup_month==12],on='learner_id'); wide.to_csv(D/'tableau_learner_12m.csv',index=False)
long=learner.merge(sites,on='site_id').merge(f,on='learner_id'); long.to_csv(D/'tableau_longitudinal.csv',index=False)
# Observed outcome association; cluster-robust SE by site. Complete-case and missingness bounds.
cc=wide[wide.responded==1].copy(); model=smf.ols('employed ~ coaching_offer + baseline_barrier + prior_tech_experience + C(modality) + C(track) + C(cohort_month)',data=cc).fit(cov_type='cluster',cov_kwds={'groups':cc.site_id}); coef=float(model.params['coaching_offer']); ci=model.conf_int().loc['coaching_offer'].tolist()
# Completion ITT all assigned, model with site clustered SE. Randomization is synthetic only.
cm=smf.ols('completed ~ coaching_offer',data=wide).fit(cov_type='cluster',cov_kwds={'groups':wide.site_id}); cci=cm.conf_int().loc['coaching_offer'].tolist()
# Earnings changes among observed respondents; zeros retained for unemployed; no causal comparison.
cc['earnings_change']=cc.annual_earnings-cc.baseline_annual_earnings
# Simple longitudinal descriptive trend, differing response sets.
trend=[]
for wave,g in long.groupby('followup_month'):
    r=g[g.responded==1]; trend.append({'month':int(wave),'eligible':len(g),'responded':len(r),'employment_rate':float(r.employed.mean()),'tech_employment_rate':float(r.tech_employed.mean()),'median_annual_earnings_all_respondents':float(r.annual_earnings.median())})
bounds=[]
for offer,g in wide.groupby('coaching_offer'):
    observed=g.employed.sum(); miss=(1-g.responded).sum(); bounds.append({'offer':int(offer),'n':len(g),'responded':int(g.responded.sum()),'observed_employment_rate':float(g.employed.mean()),'lower':float(observed/len(g)),'upper':float((observed+miss)/len(g))})
res={'n':n,'n12':len(cc),'completion_rate':float(wide.completed.mean()),'credential_rate':float(wide.credential_earned.mean()),'trend':trend,'completion_itt':float(cm.params['coaching_offer']),'completion_ci':cci,'employment_adjusted_complete_case':coef,'employment_ci':ci,'earnings_change_median':float(cc.earnings_change.median()),'missing_bounds':bounds,'itt_bound':[bounds[1]['lower']-bounds[0]['upper'],bounds[1]['upper']-bounds[0]['lower']],'validation_count':len(checks)}
(D/'results.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))
# Compact browser rows, column dictionary; no identifiers or actual persons.
cols=['region','modality','track','age_band','race_ethnicity','gender','cohort_month','completed','credential_earned','coaching_offer','baseline_annual_earnings','responded','employed','tech_employed','annual_earnings','followup_month']; js=long[cols].astype(object).where(long[cols].notna(),None).values.tolist(); (D/'browser_data.js').write_text('window.LAB_DATA='+json.dumps(js,separators=(',',':'))+';\nwindow.LAB_RESULTS='+json.dumps(res,separators=(',',':'))+';')
con.close()
