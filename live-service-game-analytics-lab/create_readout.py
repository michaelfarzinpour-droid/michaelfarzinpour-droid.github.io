import json, pathlib, zipfile, xml.etree.ElementTree as ET
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
import pandas as pd
P=pathlib.Path(__file__).parent
D=json.loads((P/'data.js').read_text()[12:-1]);A=json.loads((P/'advanced.js').read_text()[11:-1])
r=D['Retention']['rows']; n=sum(x['players'] for x in r); f=D['Funnel']['rows']; t=sum(x['tutorial'] for x in f); d7=sum(x['d7'] for x in r)
c,b=sorted(D['Experiment']['rows'],key=lambda x:x['variant']); lift=100*(b['completed']/b['assigned']-c['completed']/c['assigned'])
m=A['model']; mob=[x for x in A['diagnostics'] if x['platform']=='Mobile']; pre=next(x for x in mob if x['era']=='Before update'); post=next(x for x in mob if x['era']=='After update')
slides=[
('Project Astral Harbor','Live-Service Game Analytics & Player Intelligence Lab 2.0',['Michael Farzinpour, MCM, MA, PhD','Independent fictional scenario • synthetic telemetry • 2026']),
('Executive decision','Prioritize onboarding validation before rollout',[f'{n:,} synthetic players; {D["event_count"]:,} events',f'D7 exact-day retention {d7/n:.1%}; tutorial completion {t/n:.1%}','Run controlled mobile crash remediation; monitor stability and retention']),
('Data scope','Full 31-day relative follow-up',['Signup calendar days 0–13; region, platform, randomized arm','One player dimension and event fact table','No real game or player information']),
('Metric contract','Separate cohort and calendar metrics',['D1/D7/D30: exact-day distinct returning players','DAU/MAU: calendar activity; mature windows only','Revenue metrics gross fictional USD; no real economic claim']),
('Retention','Track observed cohort return',['Cohort heatmap exposes signup-day variation','Last-return distribution is retrospective, not permanent churn','Review denominators and follow-up completeness']),
('Onboarding','Diagnose ordered milestone leakage',[f'Tutorial completion: {t/n:.1%}','Tutorial, quest and guild steps nested in generator','Collect timestamp and failure reason in real instrumentation']),
('Progression','Identify level-clear friction',['Compare attempts, clears and first observed clear by platform','Exclude never-cleared players only from time-to-clear mean','No stage-specific real difficulty conclusions']),
('Segments','Explore early behavioral profiles',[f'K-means silhouette {A["silhouette"]:.2f}; 3 exploratory clusters','Standardized sessions, minutes and clears days 0–6','Test interventions; do not treat clusters as validated personas']),
('Inactivity model','Modest discrimination; do not deploy',[f'Holdout ROC AUC {m["auc"]:.3f}; Brier {m["brier"]:.3f}',f'{m["train_n"]:,} training / {m["test_n"]:,} held-out players','Target no sessions days 15–30; features days 0–6']),
('Monetization','Monitor sustainable economics',['ARPU, ARPPU and payer conversion use unique signups/payers','Spend deciles use SQL window function','No targeting of vulnerable players']),
('Live event','Observe, do not overclaim incrementality',['Comparable eligibility windows for signup days 0–6','Lifecycle aging can explain pre/post changes','Test randomized event eligibility']),
('Experiment','Tutorial B randomized ITT',[f'Absolute completion lift: {lift:.1f} percentage points (synthetic)','95% interval and planning calculator in lab','Guardrails: stability, retention; staged rollout']),
('Root cause','Mobile completion issue after update',[f'Before {pre["completion"]:.1%}; after {post["completion"]:.1%}',f'Post-update day-0 crash flag {post["crash_rate"]:.1%}','Validate instrumentation; reproduce crash; controlled fix']),
('Architecture & QA','Reproducible SQL and Python',['Cloud warehouse and Tableau semantic layer proposed only','Validate keys, day ranges, duplicates and amounts','Human review of AI narratives and causal language']),
('Next steps','Four-week cross-functional delivery',['Week 1: metric contract and hypothesis; week 2: extraction and QA','Week 3: diagnostics, test plan, dashboard','Week 4: guardrail review, staged remediation and monitoring'])]
prs=Presentation();prs.slide_width=Inches(13.333);prs.slide_height=Inches(7.5)
for i,(title,sub,bullets) in enumerate(slides):
 s=prs.slides.add_slide(prs.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=RGBColor.from_string('101B2B')
 def tx(x,y,w,h,text,size,color,bold=False):
  box=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));p=box.text_frame.paragraphs[0];p.text=text;p.font.name='Calibri';p.font.size=Pt(size);p.font.bold=bold;p.font.color.rgb=RGBColor.from_string(color)
 tx(.55,.4,12,.4,f'ASTRAL HARBOR  /  ANALYTICS LAB 2.0     •     {i+1:02}',15,'49DFC4',True);tx(.55,1.05,12,1,title,40,'FFFFFF',True);tx(.55,2.1,12,.85,sub,25,'AABBD0',True)
 for j,bullet in enumerate(bullets):tx(.8,3.2+j*.9,11.6,.85,'•  '+bullet,24,'ECF5FF')
 tx(.55,7,12,.3,'Fictional synthetic data • Independent portfolio work • Not Nexon or production findings',12,'AABBD0')
prs.save(P/'executive_readout.pptx')
# Tableau starter extract & native XML worksheet skeleton, explicitly unverified.
df=pd.DataFrame(A['monetization']);df.to_csv(P/'tableau_platform_metrics.csv',index=False)
wb='''<?xml version="1.0" encoding="utf-8"?>
<workbook version="18.1" source-build="2024.1" original-version="18.1" xmlns:user="http://www.tableausoftware.com/xml/user">
<datasources><datasource caption="Synthetic platform metrics" name="platform_metrics" inline="true" version="18.1"><connection class="textscan" directory="." filename="tableau_platform_metrics.csv" separator="," header="yes" field-delimiter=","/><column datatype="string" name="[platform]" role="dimension" type="nominal"/><column datatype="real" name="[revenue]" role="measure" type="quantitative"/><column datatype="integer" name="[players]" role="measure" type="quantitative"/></datasource></datasources>
<worksheets><worksheet name="Revenue by platform"><table><view><datasources><datasource name="platform_metrics" caption="Synthetic platform metrics"/></datasources><aggregation value="true"/></view><panes><pane><view><breakdown value="auto"/></view><mark class="Bar"/></pane></panes><rows>[platform_metrics].[platform]</rows><cols>SUM([platform_metrics].[revenue])</cols></table></worksheet></worksheets>
</workbook>'''
ET.fromstring(wb)
with zipfile.ZipFile(P/'tableau_handoff.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('platform_metrics.twb',wb);z.write(P/'tableau_platform_metrics.csv','tableau_platform_metrics.csv');z.writestr('README.txt','Draft native XML workbook skeleton, not tested in Tableau Desktop. Extract files to the same folder; reconnect CSV, create or repair worksheet if needed. Use player_features.csv for detailed filters. No claim of verified Tableau compatibility.')
