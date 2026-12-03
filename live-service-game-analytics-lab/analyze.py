"""Reproduce V2 analyses after running generate.py. Requires pandas, numpy, scikit-learn, openpyxl, python-pptx."""
from pathlib import Path
import pandas as pd,numpy as np,json,sqlite3,math
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.cluster import KMeans
from sklearn.metrics import roc_auc_score,accuracy_score,brier_score_loss,confusion_matrix,silhouette_score,average_precision_score
P=Path(__file__).parent
p=pd.read_csv(P/'players.csv'); e=pd.read_csv(P/'events.csv')
z=p.set_index('player_id')
for name,ev,where in [('sessions7','session',e.day_since_signup<=6),('minutes7','session_minutes',e.day_since_signup<=6),('clears7','level_clear',e.day_since_signup<=6),('tutorial','tutorial_complete',e.day_since_signup==0),('crash0','crash',e.day_since_signup==0),('return7','session',e.day_since_signup==7),('late','session',e.day_since_signup>=15),('spend','purchase',e.day_since_signup>=0),('attempts','level_attempt',e.day_since_signup>=0),('clears','level_clear',e.day_since_signup>=0)]:
 a=e[(e.event==ev)&where].groupby('player_id'); z[name]=(a.amount.sum() if name in ('minutes7','spend') else a.size()).reindex(z.index,fill_value=0)
z['inactive15_30']=(z.late==0).astype(int);z['payer']=(z.spend>0).astype(int);z['era']=np.where(z.signup_day>=7,'After update','Before update')
features=['sessions7','minutes7','clears7','tutorial','crash0']
X=z[features];y=z.inactive15_30
train,test=train_test_split(np.arange(len(z)),test_size=.3,random_state=42,stratify=y)
model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000,random_state=42)); model.fit(X.iloc[train],y.iloc[train]); pred=model.predict_proba(X.iloc[test])[:,1]; labels=(pred>=.5).astype(int)
cal=pd.DataFrame({'prob':pred,'actual':y.iloc[test].to_numpy()});cal['band']=pd.cut(cal.prob,[0,.2,.4,.6,.8,1],include_lowest=True).astype(str);cal=cal.groupby('band',observed=True).agg(n=('actual','size'),predicted=('prob','mean'),observed=('actual','mean')).reset_index()
km_features=['sessions7','minutes7','clears7']; scaled=StandardScaler().fit_transform(z[km_features]);km=KMeans(n_clusters=3,n_init=10,random_state=42).fit(scaled);z['cluster']=km.labels_+1
def agg(g):
 return g.agg(players=('sessions7','size'),avg_sessions7=('sessions7','mean'),avg_minutes7=('minutes7','mean'),avg_clears7=('clears7','mean'),inactive_rate=('inactive15_30','mean'),payer_rate=('payer','mean'),revenue=('spend','sum')).reset_index()
segments=agg(z.groupby('cluster'))
diag=z.groupby(['platform','era']).agg(players=('sessions7','size'),crash_rate=('crash0','mean'),completion=('tutorial','mean'),d7=('return7','mean')).reset_index()
mon=z.groupby('platform').agg(players=('payer','size'),payers=('payer','sum'),revenue=('spend','sum')).reset_index();mon['arpu']=mon.revenue/mon.players;mon['arppu']=mon.revenue/mon.payers
mon['payer_conversion']=mon.payers/mon.players
eligible=p[p.signup_day<=6]; ev=e.merge(eligible[['player_id','signup_day']],on='player_id');ev['calendar']=ev.signup_day+ev.day_since_signup
live=[]
for a,b in [(7,13),(14,20),(21,27)]:
 w=ev[ev.calendar.between(a,b)];session=w[w.event=='session'];live.append(dict(window=f'{a}–{b}',eligible=len(eligible),active_players=session.player_id.nunique(),sessions=len(session),event_joiners=w[w.event=='live_event_join'].player_id.nunique(),revenue=w.loc[w.event=='purchase','amount'].sum()))
last=e[e.event=='session'].groupby('player_id').day_since_signup.max();ret=[dict(day=d,returned_on_or_after=int((last>=d).sum()),pct=float((last>=d).mean()*100)) for d in range(31)]
def rec(d):return json.loads(d.round(4).to_json(orient='records'))
out={'model':{'train_n':len(train),'test_n':len(test),'prevalence':float(y.iloc[test].mean()),'auc':roc_auc_score(y.iloc[test],pred),'pr_auc':average_precision_score(y.iloc[test],pred),'top_decile_precision':float(y.iloc[test].to_numpy()[np.argsort(pred)[-len(test)//10:]].mean()),'accuracy':accuracy_score(y.iloc[test],labels),'brier':brier_score_loss(y.iloc[test],pred),'confusion':confusion_matrix(y.iloc[test],labels,labels=[0,1]).tolist(),'coefficients':[{'feature':f,'standardized_log_odds':float(c)} for f,c in zip(features,model[-1].coef_[0])],'calibration':rec(cal)},'segments':rec(segments),'silhouette':float(silhouette_score(scaled,km.labels_,sample_size=3000,random_state=42)),'diagnostics':rec(diag),'monetization':rec(mon),'live':live,'last_return':ret,'balance':rec(p.groupby(['variant','platform']).size().rename('n').reset_index())}
(P/'advanced.js').write_text('window.ADV='+json.dumps(out)+';')
z.reset_index().to_csv(P/'player_features.csv',index=False)
# Analyst workbook with reproducible tabular extracts and native Excel chart.
from openpyxl.chart import BarChart,Reference
with pd.ExcelWriter(P/'analysis_workbook.xlsx',engine='openpyxl') as w:
 p.to_excel(w,sheet_name='Players',index=False);z.reset_index().to_excel(w,sheet_name='Player features',index=False);diag.to_excel(w,sheet_name='Root cause',index=False);mon.to_excel(w,sheet_name='Monetization',index=False);segments.to_excel(w,sheet_name='Segments',index=False);pd.DataFrame(live).to_excel(w,sheet_name='Live event',index=False);cal.to_excel(w,sheet_name='Calibration',index=False)
 for ws in w.book.worksheets:
  ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
  for cell in ws[1]:cell.font=__import__('openpyxl').styles.Font(bold=True,color='FFFFFF');cell.fill=__import__('openpyxl').styles.PatternFill('solid',fgColor='173A52')
  for col in ws.columns:ws.column_dimensions[col[0].column_letter].width=min(30,max(14,len(str(col[0].value))+2))
 ws=w.book['Monetization'];chart=BarChart();chart.title='Simulated revenue by platform';chart.add_data(Reference(ws,min_col=4,min_row=1,max_row=4),titles_from_data=True);chart.set_categories(Reference(ws,min_col=1,min_row=2,max_row=4));ws.add_chart(chart,'I2')
print('AUC',out['model']['auc'],'silhouette',out['silhouette'],'events',len(e))
print(diag.to_string(index=False))
