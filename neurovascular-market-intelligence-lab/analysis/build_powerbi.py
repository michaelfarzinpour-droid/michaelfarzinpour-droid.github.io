"""Create native Power BI source (PBIP with PBIR report and TMSL model.bim).
Desktop load and refresh require Windows; not executed by this script."""
from pathlib import Path
import json,csv,uuid
ROOT=Path(__file__).resolve().parents[1]; P=ROOT/'powerbi'; NAME='Neurovascular'; R=P/(NAME+'.Report'); S=P/(NAME+'.SemanticModel')
B='https://developer.microsoft.com/json-schemas/fabric/item/report/definition/'
def write(p,x): p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,ensure_ascii=False))
def jdef(schema,**kwargs):return {'$schema':schema,**kwargs}
def schema(kind,v):return B+kind+'/'+v+'/schema.json'
def read(name):
 with open(ROOT/'data'/f'{name}.csv',encoding='utf-8') as f:return list(csv.DictReader(f))
# Import via self-contained Power Query tables. No local absolute path dependency.
kinds={'Market':('forecast',{'Year':'int64',**{k:'double' for k in ['StrokeEvents','IschemicEvents','LVOProxy','EligibilityProxy','AccessibleProxy','Procedures','DeviceUnits','TAMRevenue','SAMRevenue','MarketRevenue','IllustrativeCompanyRevenue','ASP','Share','Access','Adoption']}}),
'Accounts':('accounts',{'IllustrativeAnnualVolume':'int64','Need':'int64','Readiness':'int64','Barrier':'int64','Evidence':'int64','PriorityScore':'double'}),
'Reimbursement':('reimbursement',{k:'double' for k in ['BaseOperating','RelativeWeight','WageIndex','LaborFraction','DeviceAcquisition','OtherEpisodeCosts','ModeledOperatingPayment','ModeledPartialBalance']}),
'Competitors':('competitors',{}),'Sources':('sources',{}),'Sensitivity':('sensitivity',{'Change':'double','Revenue':'double','DeltaRevenue':'double'})}
def mstr(s):return '"'+str(s).replace('"','""').replace('\n','#(lf)')+'"'
tables={};dax=[]
for table,(fname,types) in kinds.items():
 rows=read(fname); cols=list(rows[0]);tc={k:types.get(k,'string') for k in cols}; mtypes={'string':'type text','double':'type number','int64':'Int64.Type'}
 # Table.TransformColumnTypes ensures matching types.
 m=['let','  Source = #table({'+', '.join(mstr(c) for c in cols)+'}, {']
 for i,row in enumerate(rows):m.append('    {'+', '.join(mstr(row[c]) if tc[c]=='string' else str(row[c]) for c in cols)+'}'+(',' if i<len(rows)-1 else ''))
 m+=['  }),','  Typed = Table.TransformColumnTypes(Source, {'+', '.join('{'+mstr(c)+', '+mtypes[tc[c]]+'}' for c in cols)+'})','in','  Typed']
 tables[table]={'name':table,'columns':[{'name':c,'dataType':tc[c],'sourceColumn':c,'summarizeBy':'none','formatString':('#,0' if tc[c]=='int64' else '0.00' if tc[c]=='double' else '')} for c in cols],
 'partitions':[{'name':table,'mode':'import','source':{'type':'m','expression':m}}],'measures':[]}
def measure(t,n,expr,fmt='0'):
 tables[t]['measures'].append({'name':n,'expression':expr,'formatString':fmt});dax.append(f"// {t}\n{n} = {expr}\n")
# Selected scenario and selected year always resolve to Base and 2031 if absent/multiple. Single-year context from line axis.
for col,n,fmt in [('StrokeEvents','Annual stroke anchor','#,0'),('IschemicEvents','Annual ischemic proxy','#,0'),('LVOProxy','Annual LVO proxy','#,0'),('EligibilityProxy','Annual eligibility proxy','#,0'),('AccessibleProxy','Annual accessible proxy','#,0'),('Procedures','Annual procedures','#,0'),('DeviceUnits','Annual device units','#,0'),('TAMRevenue','Annual TAM USD','$#,0'),('SAMRevenue','Annual SAM USD','$#,0'),('MarketRevenue','Annual market USD','$#,0'),('IllustrativeCompanyRevenue','Annual company proxy USD','$#,0')]:
 measure('Market',n,f'VAR S = SELECTEDVALUE(Market[Scenario], "Base") VAR Y = SELECTEDVALUE(Market[Year], 2031) RETURN CALCULATE(SUM(Market[{col}]), Market[Scenario] = S, Market[Year] = Y)',fmt)
measure('Market','Selection label','SELECTEDVALUE(Market[Scenario], "Base") & " | " & FORMAT(SELECTEDVALUE(Market[Year], 2031), "0")','')
measure('Market','Implied company share','DIVIDE([Annual company proxy USD],[Annual market USD])','0.0%')
measure('Market','Implied net unit price','DIVIDE([Annual market USD],[Annual device units])','$#,0')
measure('Market','Market CAGR 2026 2031','VAR S = SELECTEDVALUE(Market[Scenario], "Base") VAR A = CALCULATE(SUM(Market[MarketRevenue]), Market[Scenario] = S, REMOVEFILTERS(Market[Year]), Market[Year] = 2026) VAR B = CALCULATE(SUM(Market[MarketRevenue]), Market[Scenario] = S, REMOVEFILTERS(Market[Year]), Market[Year] = 2031) RETURN IF(A > 0, POWER(DIVIDE(B,A), 0.2)-1)','0.0%')
measure('Accounts','Fictional account count','DISTINCTCOUNT(Accounts[AccountID])','#,0')
measure('Accounts','Investigate count','CALCULATE(DISTINCTCOUNT(Accounts[AccountID]), Accounts[Tier] = "Investigate")','#,0')
measure('Accounts','Average priority score','AVERAGE(Accounts[PriorityScore])','0.0')
measure('Accounts','Sample volume proxy','SUM(Accounts[IllustrativeAnnualVolume])','#,0')
measure('Reimbursement','Payment proxy USD','IF(HASONEVALUE(Reimbursement[Case]), SUMX(Reimbursement, Reimbursement[BaseOperating]*Reimbursement[RelativeWeight]*(Reimbursement[LaborFraction]*Reimbursement[WageIndex]+1-Reimbursement[LaborFraction])))','$#,0')
measure('Reimbursement','Partial balance proxy USD','IF(HASONEVALUE(Reimbursement[Case]), [Payment proxy USD]-SUM(Reimbursement[DeviceAcquisition])-SUM(Reimbursement[OtherEpisodeCosts]))','$#,0')
measure('Competitors','Public product entries','COUNTROWS(Competitors)','#,0')
measure('Sources','Public source count','DISTINCTCOUNT(Sources[SourceID])','#,0')
# relationship provides source-level drill-through to competitor entries.
model={'name':NAME,'compatibilityLevel':1567,'model':{'culture':'en-US','defaultPowerBIDataSourceVersion':'powerBI_V3','tables':list(tables.values()),'relationships':[{'name':str(uuid.uuid5(uuid.NAMESPACE_URL,'comp-source')),'fromTable':'Competitors','fromColumn':'SourceID','toTable':'Sources','toColumn':'SourceID','crossFilteringBehavior':'oneDirection'}],'annotations':[{'name':'PBI_QueryOrder','value':json.dumps(list(tables))}]}}
write(S/'model.bim',model)
write(S/'definition.pbism',jdef('https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json',version='1.0',settings={}))
write(P/(NAME+'.pbip'),jdef('https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json',version='1.0',artifacts=[{'report':{'path':NAME+'.Report'}}],settings={'enableAutoRecovery':True}))
write(R/'definition.pbir',jdef('https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json',version='4.0',datasetReference={'byPath':{'path':'../'+NAME+'.SemanticModel'}}))
write(R/'definition'/'version.json',jdef(schema('versionMetadata','1.0.0'),version='2.0.0'))
write(R/'definition'/'report.json',jdef(schema('report','2.0.0'),themeCollection={'baseTheme':{'name':'CY24SU10','reportVersionAtImport':'5.59','type':'SharedResources'}},settings={}))
# Query roles: standard visuals using named model columns/measures and semantic query objects.
def ref(t,n,typ='Column'):
 return {'field':{typ:{'Expression':{'SourceRef':{'Entity':t}},'Property':n}},'queryRef':t+'.'+n,'nativeQueryRef':n}
def c(t,n):return ref(t,n)
def m(t,n):return ref(t,n,'Measure')
pages=[]
def page(label,slug):
 key='ReportSection'+uuid.uuid5(uuid.NAMESPACE_URL,slug).hex[:16];pages.append(key)
 p=R/'definition'/'pages'/key
 write(p/'page.json',jdef(schema('page','2.0.0'),name=key,displayName=label,displayOption='FitToPage',width=1280,height=720));return p
def lit(v):return {'expr':{'Literal':{'Value':v}}}
def vis(p,title,typ,box,roles):
 name=uuid.uuid5(uuid.NAMESPACE_URL,p.name+title).hex[:20]
 cfg={'visualType':typ,'query':{'queryState':{k:{'projections':v} for k,v in roles.items()}},'visualContainerObjects':{'title':[{'properties':{'show':lit('true'),'text':lit("'"+title.replace("'","''")+"'")}}]}}
 write(p/'visuals'/name/'visual.json',jdef(schema('visualContainer','2.0.0'),name=name,position=dict(zip(['x','y','z','width','height','tabOrder'],[box[0],box[1],len(list((p/'visuals').glob('*')))*1000,box[2],box[3],len(list((p/'visuals').glob('*')))*1000])),visual=cfg))
def slicer(p,t,n,x):vis(p,n,'slicer',(x,20,280,110),{'Values':[c(t,n)]})
def cards(p,t,items,y=150):
 for i,n in enumerate(items):vis(p,n,'card',(20+i*310,y,295,130),{'Values':[m(t,n)]})
p=page('Market sizing | synthetic','market')
for x,n in zip([20,330,640],['Scenario','Year','Region']):slicer(p,'Market',n,x)
cards(p,'Market',['Annual procedures','Annual TAM USD','Annual SAM USD','Annual market USD'])
vis(p,'Market opportunity ladder – annual USD','clusteredBarChart',(20,300,620,400),{'Category':[c('Market','Region')],'Y':[m('Market','Annual TAM USD'),m('Market','Annual SAM USD'),m('Market','Annual market USD')]})
vis(p,'Selected scope and funnel','tableEx',(660,300,600,400),{'Values':[m('Market',x) for x in ['Selection label','Annual stroke anchor','Annual ischemic proxy','Annual LVO proxy','Annual eligibility proxy','Annual accessible proxy','Annual procedures','Annual company proxy USD']]})
p=page('Volume forecast | scenarios','forecast')
slicer(p,'Market','Region',20);slicer(p,'Market','Scenario',330)
cards(p,'Market',['Market CAGR 2026 2031','Annual device units','Implied net unit price','Annual company proxy USD'])
vis(p,'Alternative annual market scenarios','lineChart',(20,300,620,400),{'Category':[c('Market','Year')],'Series':[c('Market','Scenario')],'Y':[m('Market','Annual market USD')]})
vis(p,'Alternative annual procedure scenarios','lineChart',(660,300,600,400),{'Category':[c('Market','Year')],'Series':[c('Market','Scenario')],'Y':[m('Market','Annual procedures')]})
p=page('Account segmentation | fictional','accounts')
for x,n in zip([20,330,640],['Region','Segment','Tier']):slicer(p,'Accounts',n,x)
cards(p,'Accounts',['Fictional account count','Investigate count','Average priority score','Sample volume proxy'])
vis(p,'Fictional segment distribution','clusteredBarChart',(20,300,450,400),{'Category':[c('Accounts','Segment')],'Y':[m('Accounts','Fictional account count')]})
vis(p,'Fictional account research queue','tableEx',(490,300,770,400),{'Values':[c('Accounts',x) for x in ['AccountID','Region','Segment','Tier','PriorityScore','IllustrativeAnnualVolume']]})
p=page('Reimbursement | synthetic inputs','reimbursement')
slicer(p,'Reimbursement','Case',20)
vis(p,'Select one case for payment card','card',(20,150,470,120),{'Values':[m('Reimbursement','Payment proxy USD')]})
vis(p,'Select one case for partial balance','card',(510,150,470,120),{'Values':[m('Reimbursement','Partial balance proxy USD')]})
vis(p,'Fictional operating payment and episode costs','tableEx',(20,300,1240,400),{'Values':[c('Reimbursement',n) for n in ['Case','BaseOperating','RelativeWeight','WageIndex','LaborFraction','DeviceAcquisition','OtherEpisodeCosts','ModeledOperatingPayment','ModeledPartialBalance']]})
p=page('Competitive evidence | public','competitive')
slicer(p,'Competitors','Company',20);slicer(p,'Competitors','Category',330)
vis(p,'Public product entries','card',(640,20,280,110),{'Values':[m('Competitors','Public product entries')]})
vis(p,'Public positioning and research questions','tableEx',(20,150,1240,300),{'Values':[c('Competitors',n) for n in ['Company','Product','Category','SourceID','Positioning','ResearchQuestion','Limitation']]})
vis(p,'Public evidence register','tableEx',(20,470,1240,230),{'Values':[c('Sources',n) for n in ['SourceID','Title','Type','Reviewed','URL']]})
write(R/'definition'/'pages'/'pages.json',jdef(schema('pagesMetadata','1.0.0'),pageOrder=pages,activePageName=pages[0]))
(P/'Measures.dax').write_text('\n'.join(dax))
print('Generated',len(pages),'pages,',len(list(R.rglob('visual.json'))),'visuals,',sum(len(t['measures']) for t in tables.values()),'DAX measures.')
