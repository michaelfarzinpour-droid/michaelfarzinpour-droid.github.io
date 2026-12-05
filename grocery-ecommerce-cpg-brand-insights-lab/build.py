import numpy as np, pandas as pd, sqlite3, json
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from openpyxl.styles import Font, PatternFill
from openpyxl.chart import BarChart, Reference
P=Path(__file__).parent
rng=np.random.default_rng(42)
n=160000
cats=['Snacks','Beverages','Dairy','Pantry']
brands=['Harvest Lane','Market Grove','Field & Finch','Orchard North','Bright Brook','Cedar Pantry','Other brands']
markets=['West','Central','East']
df=pd.DataFrame({'order_id':rng.integers(1,80001,n),'customer_id':rng.integers(1,26001,n),'week':rng.integers(1,53,n),'market':rng.choice(markets,n),'category':rng.choice(cats,n),'brand':rng.choice(brands,n,p=[.18,.16,.15,.13,.12,.11,.15]),'units':rng.integers(1,5,n)})
# Assign a single customer, week, market per basket.
for col in ['customer_id','week','market']: df[col]=df.groupby('order_id')[col].transform('first')
mask=(df.brand=='Harvest Lane')&(df.category=='Beverages')&(df.week>26)&(rng.random(n)<.24)
df.loc[mask,'brand']='Market Grove'
df['price']=np.round(rng.uniform(2,12,n),2)
df['promotion']=rng.random(n)<.22
df['sales']=(df.units*df.price*np.where(df.promotion,.9,1)).round(2)
df.to_csv(P/'transactions.csv',index=False)
a=pd.MultiIndex.from_product([range(1,53),markets,cats,brands[:-1]],names=['week','market','category','brand']).to_frame(index=False)
a['impressions']=rng.integers(8000,85000,len(a)); a['clicks']=(a.impressions*rng.uniform(.008,.035,len(a))).astype(int); a['spend']=(a.clicks*rng.uniform(.55,1.5,len(a))).round(2); a['conversions']=(a.clicks*rng.uniform(.035,.13,len(a))).astype(int); a['attributed_sales']=(a.conversions*rng.uniform(12,35,len(a))).round(2); a['availability']=rng.uniform(.83,.99,len(a)).round(4); focus=(a.brand=='Harvest Lane')&(a.category=='Beverages')&(a.week>26); a.loc[focus,'availability']=rng.uniform(.69,.85,focus.sum()).round(4); a.loc[focus,'spend']*=1.25; a['spend']=a.spend.round(2); a.to_csv(P/'advertising.csv',index=False)
exp=pd.DataFrame({'customer_id':range(1,6001),'arm':rng.permutation(np.repeat(['holdout','test'],3000))})
exp['purchase']=rng.random(6000)<np.where(exp.arm.eq('test'),.20,.17)
exp.to_csv(P/'experiment.csv',index=False)
agg=df.groupby(['week','market','category','brand'],as_index=False).agg(sales=('sales','sum'),units=('units','sum'))
score=agg.groupby(['brand','category'],as_index=False).agg(sales=('sales','sum'),units=('units','sum'))
score['share']=score.sales/score.groupby('category').sales.transform('sum')
ad=a.groupby(['brand','category'],as_index=False)[['spend','attributed_sales','impressions','clicks','conversions']].sum(); ad['roas']=ad.attributed_sales/ad.spend
score=score.merge(ad,how='left',on=['brand','category'])
buyers=df.groupby('brand').customer_id.nunique(); repeat=df.groupby(['brand','customer_id']).order_id.nunique().ge(2).groupby(level=0).mean()
basket=df[['order_id','category']].drop_duplicates(); pairs=basket.merge(basket,on='order_id'); pairs=pairs[pairs.category_x<pairs.category_y].groupby(['category_x','category_y']).size().reset_index(name='baskets')
p=exp.groupby('arm').purchase.mean(); lift=p['test']-p['holdout']; se=np.sqrt(sum(p*(1-p)/3000)); ci=[lift-1.96*se,lift+1.96*se]
summary={'transactions':len(df),'baskets':int(df.order_id.nunique()),'buyers':int(df.customer_id.nunique()),'sales':float(df.sales.sum()),'lift':float(lift),'ci':ci,'test':float(p['test']),'holdout':float(p['holdout'])}
score.to_csv(P/'scorecard.csv',index=False)
with pd.ExcelWriter(P/'brand_scorecard.xlsx',engine='openpyxl') as w:
 score.to_excel(w,sheet_name='Brand category KPIs',index=False); agg.to_excel(w,sheet_name='Weekly sales',index=False); a.to_excel(w,sheet_name='Ad performance',index=False); pairs.to_excel(w,sheet_name='Basket affinity',index=False); pd.DataFrame({'buyers':buyers,'repeat_rate':repeat}).to_excel(w,sheet_name='Buyer metrics'); pd.DataFrame([summary | {'ci':str(ci)}]).to_excel(w,sheet_name='Experiment',index=False)
 for sh in w.book:
  sh.freeze_panes='A2'; sh.auto_filter.ref=sh.dimensions
  for cell in sh[1]: cell.font=Font(color='FFFFFF',bold=True); cell.fill=PatternFill('solid',fgColor='164C42')
  for col in sh.columns: sh.column_dimensions[col[0].column_letter].width=min(38,max(15,len(str(col[0].value))+3))
 sh=w.book['Brand category KPIs']; ch=BarChart(); ch.title='Sales by brand-category'; ch.add_data(Reference(sh,min_col=3,min_row=1,max_row=29),titles_from_data=True); ch.set_categories(Reference(sh,min_col=1,min_row=2,max_row=29)); sh.add_chart(ch,'L2')
# Advanced account metrics, separate actual grocery basket analysis.
import urllib.request
for name in ['Groceries.data','Groceries.labels']:
 if not (P/name).exists():
  urllib.request.urlretrieve('https://raw.githubusercontent.com/mhahsler/arules/master/data_src/Groceries/'+name,P/name)
matrix=pd.read_csv(P/'Groceries.data',sep='\t',header=None).to_numpy(dtype=np.int32)
labels=pd.read_csv(P/'Groceries.labels',sep='\t',header=None,encoding='latin1')[1].tolist()
matrix=(matrix>0).astype(np.int32)
assert matrix.shape==(9835,169) and len(labels)==169 and np.isin(matrix,[0,1]).all()
freq=matrix.sum(axis=0); co=matrix.T@matrix; rules=[]
for i in range(len(labels)):
 for j in range(len(labels)):
  if i!=j and co[i,j]>=100:
   rules.append({'antecedent':labels[i],'consequent':labels[j],'support':float(co[i,j]/len(matrix)),'confidence':float(co[i,j]/freq[i]),'lift':float(co[i,j]*len(matrix)/(freq[i]*freq[j])),'baskets':int(co[i,j])})
rules=sorted(rules,key=lambda x:x['lift'],reverse=True)
public={'baskets':len(matrix),'items':len(labels),'mean_size':float(matrix.sum(axis=1).mean()),'top_items':[{'item':labels[i],'baskets':int(freq[i]),'support':float(freq[i]/len(matrix))} for i in np.argsort(freq)[::-1][:15]],'rules':rules[:30]}
pd.DataFrame(rules).to_csv(P/'public_grocery_rules.csv',index=False)
pd.DataFrame(public['top_items']).to_csv(P/'public_grocery_top_items.csv',index=False)
df['half']=np.where(df.week<=26,'H1','H2')
df['cost']=df.sales*.64
halves=df.groupby(['brand','category','half'],as_index=False).agg(sales=('sales','sum'),units=('units','sum'),buyers=('customer_id','nunique'),orders=('order_id','nunique'),promo=('promotion','mean'))
halves.to_csv(P/'half_year_scorecard.csv',index=False)
weekly=agg.groupby(['brand','category','week'],as_index=False).sales.sum()
weekly['prior4']=weekly.groupby(['brand','category']).sales.transform(lambda x:x.shift().rolling(4).mean())
weekly['change']=weekly.sales/weekly.prior4-1
alerts=weekly[weekly.change.abs()>.25].dropna().sort_values('change').head(60)
alerts.to_csv(P/'weekly_alerts.csv',index=False)
data={'public':public,'halves':halves.to_dict('records'),'alerts':alerts.to_dict('records'),'sales':agg.to_dict('records'),'ads':a.to_dict('records'),'buyers':buyers.to_dict(),'repeat':repeat.to_dict(),'pairs':pairs.to_dict('records'),'summary':summary}
(P/'data.json').write_text(json.dumps(data))
prs=Presentation()
slides=[('Grocery ecommerce intelligence','Fictional CPG brand partner review | 52 weeks | Synthetic data only'),('Executive summary',f'{len(df):,} order lines; {summary["baskets"]:,} baskets; ${summary["sales"]:,.0f} synthetic sales. Prioritize availability and controlled media tests, not attributed ROAS alone.'),('Category scorecard','Compare share within category and market; flag distribution and promotion differences before recommending investment.'),('Shopper behavior','Repeat means at least two distinct orders with a brand; buyer penetration uses all observed shoppers, not population estimates.'),('Basket affinity','Count distinct baskets containing both categories. Co-occurrence is not a causal cross-sell effect.'),('Retail media','ROAS = attributed sales / spend. CTR = clicks / impressions; CVR = conversions / clicks. Attribution is not incrementality.'),('Holdout experiment',f'Test {p["test"]:.1%}; holdout {p["holdout"]:.1%}; difference {lift*100:.2f} pp (95% CI {ci[0]*100:.2f} to {ci[1]*100:.2f} pp). Synthetic randomized illustration.'),('Investment decision','Test: cap spend where availability is below 90%; expand only after controlled incremental lift and margin review.'),('Weekly operating cadence','Sales and account teams review scorecard; measurement science reviews test design; brand partners validate availability and promotion planning.'),('Limitations & next steps','No real retailer or customer records. No actual advertising spend or outcome. Validate definitions, attribution windows and data access before operational use.')]
for title,body in slides:
 sl=prs.slides.add_slide(prs.slide_layouts[1]); sl.shapes.title.text=title; sl.placeholders[1].text=body
case=df[df.category.eq('Beverages')]; casebrand=case[case.brand.eq('Harvest Lane')]; c1=casebrand[casebrand.week<=26].sales.sum(); c2=casebrand[casebrand.week>26].sales.sum(); sh1=c1/case[case.week<=26].sales.sum(); sh2=c2/case[case.week>26].sales.sum(); ca=a[(a.brand=='Harvest Lane')&(a.category=='Beverages')]; ca1=ca[ca.week<=26]; ca2=ca[ca.week>26]
for title,body in [('Category growth diagnosis',f'Harvest Lane beverages: H1 sales ${c1:,.0f} vs H2 ${c2:,.0f}; category share {sh1:.2%} vs {sh2:.2%}. Half-year comparison, not YoY; seeded simulated scenario.'),('Brand partner account',f'Availability fell from {ca1.availability.mean():.1%} to {ca2.availability.mean():.1%}; media spend rose from ${ca1.spend.sum():,.0f} to ${ca2.spend.sum():,.0f}. Investigate shelf constraints before renewal; descriptive, not causal.'),('Price volume bridge','Change in units at baseline price plus price change at current units reconciles total sales.'),('Public grocery evidence',f'{public["baskets"]:,} observed baskets; {public["items"]} categories. Separate from synthetic advertising.'),('Public basket opportunity',f'Top rule by lift among pairs with at least 100 baskets: {rules[0]["antecedent"]} → {rules[0]["consequent"]}; descriptive only.'),('Sales enablement','Test incremental spend after shelf recovery; reserve budget otherwise.'),('Client objection','Attributed ROAS does not establish incremental sales; propose holdout with agreed success metric.'),('Margin sensitivity','Calculate incremental revenue required to cover spend at assumed margin.'),('Automation','Refresh weekly scorecards and flag deviations from trailing four-week baseline.'),('Governance','Document assumptions, QA checks, source provenance, and human approval before sharing.')]:
 sl=prs.slides.add_slide(prs.slide_layouts[1]); sl.shapes.title.text=title; sl.placeholders[1].text=body
prs.save(P/'executive_readout.pptx')
print(summary)
agg.merge(a,on=['week','market','category','brand'],how='left',validate='one_to_one').to_csv(P/'tableau_ready.csv',index=False)
