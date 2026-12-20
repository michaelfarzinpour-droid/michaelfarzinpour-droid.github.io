"""Repeatable public-anchor + synthetic scenario model (standard library only)."""
import csv,json,random,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/'data'
DATE='2026-12-19'
SOURCES=[
('CDC01','CDC Stroke Facts','https://www.cdc.gov/stroke/data-research/facts-stats/','Public epidemiology','795,000+ annual U.S. strokes; approximately 87% ischemic. 795,000 is modeled as a conservative anchor, not a 2026 observed count.'),
('STR01','Stryker acute ischemic stroke portfolio','https://www.stryker.com/us/en/portfolios/neurotechnology-spine/neurovascular/acute-ischemic-stroke.html','Manufacturer portfolio','Lists ischemic stroke thrombectomy products, including aspiration accessories. No comparative efficacy or market share inferred.'),
('STR02','Stryker Trevo NXT','https://www.stryker.com/us/en/neurovascular/products/trevo-nxt.html','Manufacturer product page','Trevo NXT ProVue Retriever; manufacturer describes combination technique with aspiration catheters.'),
('MED01','Medtronic Solitaire X','https://www.medtronic.com/en-us/healthcare-professionals/products/neurological/neurovascular/stent-retrievers/solitaire-x-revascularization-device.html','Manufacturer product page','Stent retriever for acute ischemic stroke; consult applicable labeling; no head-to-head conclusion.'),
('PEN01','Penumbra neuro thrombectomy','https://www.penumbrainc.com/products/neuro-thrombectomy/','Manufacturer portfolio','RED reperfusion catheters, 3D revascularization device, aspiration source and accessories.'),
('CMS01','CMS inpatient prospective payment system','https://www.cms.gov/cms-guide-medical-technology-companies-and-other-interested-parties/payment/ipps','Government payment framework','Hospital discharge-based payment; not a device-level reimbursement guarantee.'),
('CMS02','CMS Medicare payment systems','https://www.cms.gov/Outreach-and-Education/Medicare-Learning-Network-MLN/MLNProducts/html/medicare-payment-systems.html','Government methodology','MS-DRG weights reflect relative resources; wage adjustments and other payment factors apply.'),
('CMS03','FY 2027 IPPS final rule and correction','https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps/fy-2027-ipps-final-rule-home-page','Government final rule','Current reference for FY 2027 rates and supplemental data; verify discharge date and applicable correction.'),
('CMS04','FY 2026 v43.0 MS-DRG definitions','https://www.cms.gov/icd10m/FY2026-fr-v43-fullcode-cms/fullcode_cms/P0004.html','Historical coding reference','025–027 family craniotomy and endovascular intracranial procedures; historical example only; verify current grouper with coding specialist.'),
('FDA01','FDA 510(k) database','https://www.fda.gov/medical-devices/510k-clearances/search-releasable-510k-database','Regulatory verification','Check device-specific clearance record, labeling and decision date before publishing a claim.'),
('FDA02','FDA MAUDE limitations','https://www.fda.gov/medical-devices/mandatory-reporting-requirements-manufacturers-importers-and-device-user-facilities/about-manufacturer-and-user-facility-device-experience-maude-database','Regulatory methodology','Reports cannot establish device incidence, relative safety or causal attribution.'),
('MS01','Microsoft PBIR documentation','https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report','Technical documentation','PBIR report points to semantic model via relative path.'),
('MS02','Microsoft semantic model documentation','https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset','Technical documentation','PBIP semantic model may use model.bim (TMSL).')]
COMP=[
('Stryker','Trevo NXT ProVue Retriever','Stent retriever','STR02','Public product positioning: combination technique with aspiration','Verify workflow preference and training requirements','No clinical superiority, price or share claim'),
('Stryker','AXS Universal Aspiration Set','Aspiration accessories','STR01','Listed in AIS portfolio','Assess system compatibility and purchasing workflow','No price, share or clinical outcome claim'),
('Medtronic','Solitaire X','Stent retriever','MED01','Public product page describes clot retrieval in AIS','Compare customer evaluation criteria, not performance','No head-to-head evidence reviewed'),
('Penumbra','RED reperfusion catheter family','Aspiration catheter','PEN01','Integrated aspiration portfolio','Investigate hospital procurement and inventory preferences','No net price or share claim'),
('Penumbra','3D Revascularization Device','Clot retrieval device','PEN01','Component of neuro thrombectomy portfolio','Monitor product portfolio and combination positioning','No comparative efficacy claim'),
('Penumbra','Penumbra ENGINE','Aspiration source','PEN01','Component of integrated thrombectomy system','Explore capital equipment and service decision factors','No cost or performance superiority claim')]
# Scenario constants: modeling assumptions, NOT commercial or clinical observations.
SCENARIOS={
'Conservative':dict(stroke_growth=.005,lvo=.20,eligible=.48,access=.48,access_step=.008,adoption=.58,adoption_step=.008,devices=1.45,asp=4600,price_growth=-.025,share=.14,share_step=.001),
'Base':dict(stroke_growth=.012,lvo=.24,eligible=.55,access=.60,access_step=.022,adoption=.68,adoption_step=.015,devices=1.60,asp=5000,price_growth=-.01,share=.18,share_step=.008),
'Expansion':dict(stroke_growth=.018,lvo=.28,eligible=.60,access=.68,access_step=.03,adoption=.75,adoption_step=.018,devices=1.75,asp=5400,price_growth=.005,share=.21,share_step=.012)}
REGIONS={'Northeast':.18,'Midwest':.21,'South':.38,'West':.23}
ANCHOR=795000; ISCHEMIC=.87
def calc(a,year,region_weight=1):
 t=year-2026
 stroke=ANCHOR*(1+a['stroke_growth'])**t*region_weight
 ischemic=stroke*ISCHEMIC; lvo=ischemic*a['lvo']; eligible=lvo*a['eligible']
 access=min(1,a['access']+a['access_step']*t); accessible=eligible*access
 uptake=min(1,a['adoption']+a['adoption_step']*t); procedures=accessible*uptake
 units=procedures*a['devices']; asp=a['asp']*(1+a['price_growth'])**t
 tam_units=eligible*a['devices']; sam_units=accessible*a['devices']; share=min(1,a['share']+a['share_step']*t)
 return dict(StrokeEvents=stroke,IschemicEvents=ischemic,LVOProxy=lvo,EligibilityProxy=eligible,AccessibleProxy=accessible,Procedures=procedures,DeviceUnits=units,TAMRevenue=tam_units*asp,SAMRevenue=sam_units*asp,MarketRevenue=units*asp,IllustrativeCompanyRevenue=units*asp*share,ASP=asp,Share=share,Access=access,Adoption=uptake)
def save_csv(path,rows):
 rows=list(rows); assert rows
 with open(path,'w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def generate():
 DATA.mkdir(exist_ok=True)
 sources=[dict(SourceID=a,Title=b,URL=c,Type=d,Interpretation=e,Reviewed=DATE) for a,b,c,d,e in SOURCES]
 comp=[dict(Company=a,Product=b,Category=c,SourceID=d,Positioning=e,ResearchQuestion=f,Limitation=g,Reviewed=DATE,Status='Public positioning; labeling check required') for a,b,c,d,e,f,g in COMP]
 forecasts=[dict(Scenario=s,Year=y,Region=r,**{k:round(v,6) for k,v in calc(a,y,w).items()}) for s,a in SCENARIOS.items() for y in range(2026,2032) for r,w in REGIONS.items()]
 rng=random.Random(579752); segments=['Comprehensive center proxy','Thrombectomy-capable proxy','Referral network proxy']
 accounts=[]
 for i in range(72):
  region=list(REGIONS)[i%4]; segment=segments[(i//4)%3]
  vol=rng.randint(85,230) if segment==segments[0] else rng.randint(30,100) if segment==segments[1] else rng.randint(8,35)
  need=rng.randint(1,5); readiness=rng.randint(1,5); barrier=rng.randint(1,5); evidence=rng.randint(1,5)
  score=round(100*(.35*min(vol/230,1)+.25*need/5+.20*readiness/5+.10*(6-barrier)/5+.10*evidence/5),1)
  accounts.append(dict(AccountID=f'FIC-{i+1:03}',Region=region,Segment=segment,IllustrativeAnnualVolume=vol,Need=need,Readiness=readiness,Barrier=barrier,Evidence=evidence,PriorityScore=score,Tier='Investigate' if score>=65 else 'Monitor' if score>=45 else 'Defer'))
 # Illustrative hospital economic scenarios, not billed codes, rates or payer estimates.
 reimb=[]
 for label,base,weight,wage,device,other in [('Low',6600,3.0,.95,9500,13200),('Reference',6600,3.5,1.05,8500,13200),('High',6600,4.0,1.20,7500,13200)]:
  labor=.66; payment=base*weight*(labor*wage+1-labor)
  reimb.append(dict(Case=label,BaseOperating=base,RelativeWeight=weight,WageIndex=wage,LaborFraction=labor,DeviceAcquisition=device,OtherEpisodeCosts=other,ModeledOperatingPayment=round(payment,2),ModeledPartialBalance=round(payment-device-other,2)))
 # one factor at a time at 2031 base; not probabilities or confidence intervals
 base=calc(SCENARIOS['Base'],2031)['MarketRevenue']; sensitivity=[]
 for key,delta in [('lvo',.03),('eligible',.05),('access',.05),('adoption',.05),('devices',.2),('asp',500)]:
  for sign in [-1,1]:
   a=dict(SCENARIOS['Base']); a[key]+=sign*delta
   value=calc(a,2031)['MarketRevenue']; sensitivity.append(dict(Driver=key,Change=sign*delta,Revenue=value,DeltaRevenue=value-base))
 assumptions=[dict(Scenario=s,Parameter=k,Value=v,Status='Synthetic assumption',Rationale='For sensitivity/decision exercise; validate using claims, field research and approved commercial records.') for s,a in SCENARIOS.items() for k,v in a.items()]
 assumptions += [dict(Scenario='All',Parameter='annual_strokes_anchor',Value=ANCHOR,Status='Public anchor (CDC01)',Rationale='Conservative anchor; not observed 2026 count'),dict(Scenario='All',Parameter='ischemic_fraction',Value=ISCHEMIC,Status='Public anchor (CDC01)',Rationale='Approximate CDC proportion')]
 for name,rows in [('sources',sources),('competitors',comp),('forecast',forecasts),('accounts',accounts),('reimbursement',reimb),('sensitivity',sensitivity),('assumptions',assumptions)]:save_csv(DATA/f'{name}.csv',rows)
 payload=dict(sources=sources,competitors=comp,forecast=forecasts,accounts=accounts,reimbursement=reimb,sensitivity=sensitivity,assumptions=assumptions,scenarios=SCENARIOS,regions=REGIONS,anchor=ANCHOR,ischemic=ISCHEMIC)
 (DATA/'lab_data.json').write_text(json.dumps(payload,indent=2))
 (ROOT/'data.js').write_text('window.LAB_DATA='+json.dumps(payload,separators=(',',':'))+';\n')
 return payload
if __name__=='__main__': 
 d=generate(); print('Forecast rows:',len(d['forecast']),'accounts:',len(d['accounts']),'public sources:',len(d['sources']))
 for s,a in SCENARIOS.items():
  for y in [2026,2031]:
   v=calc(a,y); print(s,y,round(v['Procedures']),round(v['MarketRevenue']/1e6,2),round(v['IllustrativeCompanyRevenue']/1e6,2))
