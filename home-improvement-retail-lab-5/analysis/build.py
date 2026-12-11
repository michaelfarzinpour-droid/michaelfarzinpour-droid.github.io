from pathlib import Path
import numpy as np, pandas as pd, json, sqlite3
from scipy.stats import norm
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, brier_score_loss
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from statsmodels.stats.inter_rater import cohens_kappa
P=Path(__file__).resolve().parents[1]; D=P/'data'; D.mkdir(exist_ok=True)
r=np.random.default_rng(20261210)
def dump(df,name): df.to_csv(D/(name+'.csv'),index=False); return df
def clean(o): return json.loads(json.dumps(o,default=lambda x: x.item() if hasattr(x,'item') else str(x),allow_nan=False))
def pct(x): return round(float(np.mean(x)*100),2)
def wilson(k,n):
 z=1.95996398454;p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return [round(100*(c-h),2),round(100*(c+h),2)]
def diff(a,b):
 a=np.asarray(a);b=np.asarray(b); d=a.mean()-b.mean();se=np.sqrt(a.var(ddof=1)/len(a)+b.var(ddof=1)/len(b));return dict(lift_pp=round(d*100,2),ci=[round((d-1.96*se)*100,2),round((d+1.96*se)*100,2)],n_t=len(a),n_c=len(b),treatment=pct(a),control=pct(b))
# Stratified fictional customer panel. Survey fields and independent subsequent behavior.
n=3600; seg=np.repeat(['DIY','Pro','DIFM'],[1500,1200,900]); r.shuffle(seg); region=r.choice(['West','South','Midwest','Northeast'],n,p=[.26,.36,.22,.16]); channel=r.choice(['Store','Web','App'],n,p=[.51,.32,.17]); wave=r.integers(1,5,n); category=r.choice(['Paint','Tools','Lawn & garden','Building materials','Appliances','Flooring'],n); ids=np.arange(1,n+1)
weights=pd.Series(seg).map({'DIY':.55/(1500/n),'Pro':.30/(1200/n),'DIFM':.15/(900/n)}).to_numpy(); availability=np.clip(np.rint(r.normal(3.8-.45*(seg=='Pro')-.23*(wave==4),.95,n)),1,5).astype(int); price=np.clip(np.rint(r.normal(3.5,.95,n)),1,5).astype(int); expertise=np.clip(np.rint(r.normal(3.7-.35*(seg=='DIFM'),.9,n)),1,5).astype(int); delivery=np.clip(np.rint(r.normal(3.6-.33*(channel!='Store'),.95,n)),1,5).astype(int); ease=np.clip(np.rint(r.normal(3.7-.3*(channel=='App'),.9,n)),1,5).astype(int)
sig=lambda z:1/(1+np.exp(-z)); sat=r.binomial(1,sig(-.25+.7*(availability-3)+.32*(price-3)+.40*(expertise-3)+.45*(delivery-3)+.25*(ease-3))); loyalty=r.binomial(1,sig(-.7+.65*sat+.6*(seg=='Pro'))); intent=r.binomial(1,sig(-.5+.95*sat+.65*loyalty+.2*(seg=='Pro'))); nps=np.clip(np.rint(r.normal(6.1+2.05*sat,1.75,n)),0,10).astype(int); crm=dump(pd.DataFrame(dict(customer_id=ids,segment=seg,region=region,loyalty_member=loyalty)),'crm_synthetic'); survey=pd.DataFrame(dict(customer_id=ids,wave=wave,segment=seg,region=region,channel=channel,category=category,weight=weights,availability=availability,price_value=price,expertise=expertise,fulfillment=delivery,digital_ease=ease,satisfied=sat,repurchase_intent=intent,recommend_0_10=nps,eligible=1,attention_pass=1,duration_sec=r.integers(190,900,n)))
# Append 96 deliberately invalid fieldwork rows: duplicates, ineligible, attention failures, speeders.
raw=survey.copy(); bad=[]
for kind in ['duplicate','ineligible','attention','speeder']:
 x=survey.sample(24,random_state=110+len(bad)).copy();x['seeded_issue']=kind
 if kind!='duplicate': x['customer_id']=np.arange(n+1+len(bad)*24,n+25+len(bad)*24)
 if kind=='ineligible':x['eligible']=0
 if kind=='attention':x['attention_pass']=0
 if kind=='speeder':x['duration_sec']=40
 bad.append(x)
raw['seeded_issue']='none'; raw=pd.concat([raw,*bad],ignore_index=True);dump(raw,'survey_raw_synthetic'); flags=np.select([raw.customer_id.duplicated(),raw.eligible.eq(0),raw.attention_pass.eq(0),raw.duration_sec.lt(120)],['duplicate','ineligible','attention','speeder'],default='pass'); raw['qa_result']=flags; dump(raw[['customer_id','seeded_issue','qa_result']],'fieldwork_audit'); s=dump(raw[raw.qa_result=='pass'].drop(columns=['seeded_issue','qa_result']),'survey_clean_synthetic')
# Subsequent 90-day behavior on same fictional cohort; no causal claims.
rep=r.binomial(1,sig(-1.2+.9*sat+.58*loyalty+.32*(availability-3)+.35*(seg=='Pro'))); spend=np.where(rep,np.round(r.lognormal(5.3+.72*(seg=='Pro'),.65,n),2),0); order_count=np.where(rep,r.poisson(1.6,n)+1,0); tx=dump(pd.DataFrame(dict(customer_id=ids,repeat_90d=rep,spend_90d=spend,order_count_90d=order_count)),'transactions_synthetic'); digital=dump(pd.DataFrame(dict(customer_id=ids,site_visits=r.poisson(3+1.5*(channel!='Store'),n),inventory_lookup=r.binomial(1,.5,n),cart_abandon=r.binomial(1,sig(-.5-.35*(availability-3)),n))),'digital_synthetic'); joined=s.merge(crm.drop(columns=['segment','region']),on='customer_id',validate='one_to_one').merge(tx,on='customer_id',validate='one_to_one').merge(digital,on='customer_id',validate='one_to_one');dump(joined,'customer_joined_synthetic')
# Fictional aggregate category panel with fixed market perimeter; not real brand share.
rows=[]
for w in range(1,53):
 for rg in ['West','South','Midwest','Northeast']:
  for cat in ['Paint','Tools','Lawn & garden','Building materials','Appliances','Flooring']:
   total=int(r.integers(50000,160000)*(1+.16*np.sin(w/52*2*np.pi))); share=.24+(.022 if rg=='South' else 0)-(.035 if cat=='Building materials' and w>=40 else 0)+r.normal(0,.009); a=round(total*share);b=round(total*(.32+r.normal(0,.009)));rows.append([w,rg,cat,total,a,b,total-a-b])
market=dump(pd.DataFrame(rows,columns=['week','region','category','covered_sales','fictional_retailer_sales','competitor_a_sales','other_sales']),'market_panel_synthetic')
# Randomized simulated pilot; two equally sized arms, observed outcome modeled from assigned treatment.
pn=6000; arm=np.repeat([0,1],pn//2);r.shuffle(arm); ps=r.choice(['DIY','Pro','DIFM'],pn,p=[.55,.30,.15]); p=.25+.06*(ps=='Pro')+.045*arm; outcome=r.binomial(1,p); refund=r.binomial(1,.035+.002*arm);pilot=dump(pd.DataFrame(dict(experiment_id=np.arange(1,pn+1),segment=ps,assigned_treatment=arm,completed_purchase=outcome,refund=refund)),'pilot_synthetic')
# Price test, independent randomized monadic Gabor-Granger-like offer (not repeated within person).
prices=np.repeat([39,49,59,69,79],240);r.shuffle(prices); buys=r.binomial(1,sig(2.8-.055*prices)); pricing=dump(pd.DataFrame(dict(respondent_id=np.arange(1,1201),price=prices,stated_buy=buys)),'pricing_synthetic')
# Randomized paired conjoint tasks, conditional logit using differences (no intercept). Each choice set two profiles.
rr=[]
for i in range(400):
 for task in range(1,7):
  a=np.array([r.choice([39,49,59,69]),r.integers(0,2),r.integers(0,2),r.integers(0,2)]);b=np.array([r.choice([39,49,59,69]),r.integers(0,2),r.integers(0,2),r.integers(0,2)])
  d=a-b; chosen=r.binomial(1,sig(d@np.array([-.055,.85,.45,.62]))); rr.append([i+1,task,*a,*b,chosen])
con=dump(pd.DataFrame(rr,columns=['respondent_id','task','a_price','a_stock','a_pickup','a_guidance','b_price','b_stock','b_pickup','b_guidance','choose_a']),'conjoint_synthetic'); dif=con.iloc[:,2:6].to_numpy()-con.iloc[:,6:10].to_numpy(); cm=LogisticRegression(fit_intercept=False,C=1e6).fit(dif,con.choose_a)
# MaxDiff best-minus-worst on balanced randomly sampled tasks; descriptive counts normalized by exposure.
attrs=['In stock','Low price','Expert advice','Fast pickup','Delivery certainty','Loyalty rewards']; util=np.array([1.3,.85,.65,.8,1.0,.3]);rr=[]
for i in range(300):
 for t in range(1,7):
  aset=r.choice(6,4,replace=False); scores=util[aset]+r.gumbel(size=4);best=aset[scores.argmax()];worst=aset[scores.argmin()];rr.append([i+1,t,'|'.join(attrs[j] for j in aset),attrs[best],attrs[worst]])
md=dump(pd.DataFrame(rr,columns=['respondent_id','task','shown','best','worst']),'maxdiff_synthetic')
maxdiff=[dict(attribute=a,score=round((md.best.eq(a).sum()-md.worst.eq(a).sum())/md.shown.str.split('|',regex=False).apply(lambda x:a in x).sum(),3)) for a in attrs]
# Scripted excerpts, two simulated coding passes; no humans interviewed.
themes={'Stock certainty':['The website said available but the shelf was empty.','I need to know stock before I drive over.','My crew cannot wait for missing materials.'],'Pickup friction':['The pickup window was unclear.','I waited at the pickup counter.','I want a ready confirmation.'],'Price clarity':['The total cost was unclear until checkout.','I need an itemized project price.','The discount conditions were confusing.'],'Expert guidance':['I needed help selecting compatible parts.','A clear installation guide would help.','I want advice from someone who knows the project.']}; rr=[]; labels=list(themes)
for i in range(120):
 t=r.choice(labels,p=[.4,.25,.18,.17]); t2=t if r.random()<.86 else r.choice([a for a in labels if a!=t]); rr.append([i+1,r.choice(['DIY','Pro','DIFM']),r.choice(themes[t]),t,t2])
qual=dump(pd.DataFrame(rr,columns=['excerpt_id','segment','scripted_excerpt','reference_code','simulated_second_code']),'qualitative_synthetic'); mat=pd.crosstab(qual.reference_code,qual.simulated_second_code).reindex(index=labels,columns=labels,fill_value=0); kap=cohens_kappa(mat.to_numpy()).kappa
# Real public historical data copied from FRED as observed Dec 10 2026, SA USD millions, not linked to synthetic panel.
vals=[41247,41663,42484,42769,41744,42179,41887,42053,42241,41826,42366,42906,43235,43342,43842,43909,43841,44366,44233,44305,43959]; public=dump(pd.DataFrame({'month':pd.date_range('2025-01-01',periods=len(vals),freq='MS').strftime('%Y-%m'),'retail_sales_millions_sa':vals,'source':'https://fred.stlouisfed.org/data/MRTSSM444USS'}),'public_census_retail_sales')
# Modeling: held-out train/test, features known at survey date, target future repeat purchase; no post-outcome leakage.
features=['availability','price_value','expertise','fulfillment','digital_ease','satisfied','loyalty_member']; X=joined[features].copy(); X['Pro']=(joined.segment=='Pro').astype(int); X['DIFM']=(joined.segment=='DIFM').astype(int); xtr,xte,ytr,yte=train_test_split(X,joined.repeat_90d,test_size=.30,random_state=2026,stratify=joined.repeat_90d); model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000)); model.fit(xtr,ytr); pred=model.predict_proba(xte)[:,1]; coeff=model[-1].coef_[0];
# Key driver association (satisfaction), logistic model unstandardized ratings + segment controls, no causal interpretation.
import statsmodels.api as sm
XX=sm.add_constant(X.drop(columns=['satisfied','loyalty_member']).astype(float)); fit=sm.Logit(joined.satisfied,XX).fit(disp=False); ci=fit.conf_int(); drivers=[dict(driver=k,odds_ratio=round(float(np.exp(fit.params[k])),3),low=round(float(np.exp(ci.loc[k,0])),3),high=round(float(np.exp(ci.loc[k,1])),3)) for k in features[:5]]
# Aggregates for offline filter UI. All groups include unweighted denominators, weighted estimates separate.
groups=[]
for ss in ['All','DIY','Pro','DIFM']:
 for cc in ['All','Store','Web','App']:
  for rg in ['All','West','South','Midwest','Northeast']:
   q=joined[(joined.customer_id.notna() if ss=='All' else joined.segment.eq(ss)) & (joined.customer_id.notna() if cc=='All' else joined.channel.eq(cc)) & (joined.customer_id.notna() if rg=='All' else joined.region.eq(rg))];
   if len(q)==0:continue
   groups.append(dict(segment=ss,channel=cc,region=rg,n=len(q),weighted_satisfaction=round(100*np.average(q.satisfied,weights=q.weight),2),satisfaction=pct(q.satisfied),ci=wilson(int(q.satisfied.sum()),len(q)),nps=round(100*(q.recommend_0_10.ge(9).mean()-q.recommend_0_10.le(6).mean()),2),repeat=pct(q.repeat_90d),avg_spend=round(q.spend_90d.mean(),2),ratings={k:round(q[k].mean(),2) for k in features[:5]}))
market_agg=[]
for rg in ['All','West','South','Midwest','Northeast']:
 for c in ['All']+list(market.category.unique()):
  m=market[(market.week.notna() if rg=='All' else market.region.eq(rg)) & (market.week.notna() if c=='All' else market.category.eq(c))]; series=m.groupby('week')[['fictional_retailer_sales','covered_sales']].sum(); shares=(100*series.fictional_retailer_sales/series.covered_sales).round(2); early=m[m.week<=13];late=m[m.week>=40]; f=lambda x:100*x.fictional_retailer_sales.sum()/x.covered_sales.sum();market_agg.append(dict(region=rg,category=c,series=shares.tolist(),early=round(f(early),2),late=round(f(late),2),delta=round(f(late)-f(early),2)))
price_stats=[dict(price=int(p),n=len(g),intent=pct(g.stated_buy),revenue_index=round(p*g.stated_buy.mean(),2),ci=wilson(int(g.stated_buy.sum()),len(g))) for p,g in pricing.groupby('price')]
pstats=diff(pilot[pilot.assigned_treatment.eq(1)].completed_purchase,pilot[pilot.assigned_treatment.eq(0)].completed_purchase); refunds=diff(pilot[pilot.assigned_treatment.eq(1)].refund,pilot[pilot.assigned_treatment.eq(0)].refund)
checks={'survey raw rows':len(raw)==3696,'exact 96 excluded':(raw.qa_result!='pass').sum()==96,'all seeded issues identified':(raw.loc[raw.seeded_issue!='none','qa_result']==raw.loc[raw.seeded_issue!='none','seeded_issue']).all(),'clean customer keys unique':s.customer_id.is_unique,'all four customer files joined':len(joined)==3600,'weights sum to sample':abs(s.weight.sum()-3600)<1e-6,'weights positive':(s.weight>0).all(),'market sales reconcile':(market.fictional_retailer_sales+market.competitor_a_sales+market.other_sales==market.covered_sales).all(),'market sales nonnegative':(market.iloc[:,3:]>=0).all().all(),'balanced pilot':pilot.assigned_treatment.value_counts().tolist()==[3000,3000],'pilot binary outcomes':pilot.completed_purchase.isin([0,1]).all(),'conjoint 6 tasks each':con.groupby('respondent_id').size().eq(6).all(),'maxdiff 6 tasks each':md.groupby('respondent_id').size().eq(6).all(),'qual coding complete':qual.notna().all().all(),'public 21 months':len(public)==21,'heldout 1080':len(xte)==1080,'no target leakage':'repeat_90d' not in X.columns,'no missing clean survey':s.notna().all().all(),'rating range':s[features[:5]].apply(lambda x:x.between(1,5).all()).all(),'unique experiment keys':pilot.experiment_id.is_unique,'all groups computed':len(groups)==80,'market filter combinations':len(market_agg)==35,'public separate from joins':not any('retail_sales_millions_sa' in x for x in joined.columns),'all price groups balanced':pricing.groupby('price').size().eq(240).all()};assert all(checks.values()),checks
# SQL cross-check against raw CSV in memory; executable example shipped.
conn=sqlite3.connect(':memory:');joined.to_sql('customers',conn,index=False);market.to_sql('market',conn,index=False);sql='SELECT segment, COUNT(*) n, ROUND(100.0*AVG(satisfied),2) satisfaction_pct, ROUND(100.0*AVG(repeat_90d),2) repeat_pct FROM customers GROUP BY segment ORDER BY segment';sql_rows=pd.read_sql_query(sql,conn);dump(sql_rows,'sql_segment_check');checks['SQL segment n reconciles']=sql_rows.n.sum()==n;assert all(checks.values())
res=clean(dict(groups=groups,market=market_agg,public=public[['month','retail_sales_millions_sa']].values.tolist(),public_yoy=round((vals[-1]/vals[8]-1)*100,2),drivers=drivers,model=dict(auc=round(roc_auc_score(yte,pred),3),brier=round(brier_score_loss(yte,pred),3),baseline_brier=round(brier_score_loss(yte,np.repeat(ytr.mean(),len(yte))),3),train_n=len(xtr),test_n=len(xte),standardized_coefficients=dict(zip(X.columns,np.round(coeff,3)))),pilot=pstats,refunds=refunds,prices=price_stats,conjoint=dict(zip(['price','stock','pickup','guidance'],np.round(cm.coef_[0],4))),maxdiff=maxdiff,qual=dict(counts=qual.reference_code.value_counts().to_dict(),agreement=pct(qual.reference_code==qual.simulated_second_code),kappa=round(kap,3)),qa=raw.qa_result.value_counts().to_dict(),checks={k:bool(v) for k,v in checks.items()},counts={'survey_raw':len(raw),'survey_clean':len(s),'market':len(market),'pilot':len(pilot),'pricing':len(pricing),'conjoint':len(con),'maxdiff':len(md),'qualitative':len(qual),'crm':len(crm),'transactions':len(tx),'digital':len(digital)}))
(D/'results.json').write_text(json.dumps(res,indent=2));(P/'results.js').write_text('window.LAB = '+json.dumps(res)+';\n');(D/'validation.json').write_text(json.dumps(res['checks'],indent=2));print(json.dumps({k:res[k] for k in ['pilot','refunds','model','drivers','prices','conjoint','maxdiff','qual','qa','public_yoy','counts']},indent=2));print('Building materials',next(m for m in market_agg if m['region']=='All' and m['category']=='Building materials'));print('QA',sum(checks.values()),'/',len(checks))
