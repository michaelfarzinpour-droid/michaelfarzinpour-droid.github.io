from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
import json,pathlib
P=pathlib.Path(__file__).parent; R=json.loads((P/'data/results.json').read_text()); G=R['groups']; F=R['fiscal']; D=R['did']
p=Presentation();p.slide_width=Inches(13.333);p.slide_height=Inches(7.5)
GREEN=RGBColor.from_string('194735'); DARK=RGBColor.from_string('17352B'); GRAY=RGBColor.from_string('54665F'); LIGHT=RGBColor.from_string('EFF4F0'); GOLD=RGBColor.from_string('996424'); WHITE=RGBColor(255,255,255)
def rect(s,x,y,w,h,c):
 sh=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h));sh.fill.solid();sh.fill.fore_color.rgb=c;sh.line.fill.background();return sh
def txt(s,x,y,w,h,t,sz=22,c=DARK,bold=False):
 sh=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=sh.text_frame;tf.word_wrap=True;tf.margin_left=0;tf.margin_right=0;tf.margin_top=0;tf.margin_bottom=0;tf.text=t
 for par in tf.paragraphs:
  for r in par.runs:r.font.name='Aptos';r.font.size=Pt(sz);r.font.bold=bold;r.font.color.rgb=c
 return sh
def slide(title,sub=''):
 s=p.slides.add_slide(p.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=WHITE;rect(s,0,0,13.333,.14,GREEN);txt(s,.55,.35,12.2,.68,title,30,GREEN,True);txt(s,.55,1.08,12.2,.43,sub,15,GRAY);rect(s,.55,7.12,12.2,.02,RGBColor.from_string('CBD8D0'));txt(s,.55,7.20,10.7,.2,'INDEPENDENT AI-ASSISTED SIMULATION  |  ALL OPERATING DATA AND COSTS FICTIONAL  |  DEC 2026',9,GRAY);txt(s,12.1,7.18,.65,.25,f'{len(p.slides):02}',10,GRAY);return s
def block(s,x,y,w,h,title,body):
 rect(s,x,y,w,h,LIGHT);txt(s,x+.22,y+.19,w-.44,.6,title,21,GREEN,True);txt(s,x+.22,y+.95,w-.44,h-1.07,body,18,DARK)
def big(s,x,y,w,label,val,caption):
 rect(s,x,y,w,1.65,LIGHT);txt(s,x+.17,y+.14,w-.34,.32,label,15,GRAY);txt(s,x+.17,y+.48,w-.34,.63,val,34,GREEN,True);txt(s,x+.17,y+1.14,w-.34,.39,caption,13,GRAY)
s=p.slides.add_slide(p.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=GREEN;txt(s,.7,.7,12,.45,'LEGISLATIVE OPERATIONS  /  WORK SAMPLE  /  VERSION 3.0',16,WHITE,True);txt(s,.7,1.65,11.7,2.5,'Performance measurement,\ngovernment process improvement\n& fiscal analysis',38,WHITE,True);txt(s,.7,4.65,11.6,.85,'Fictional application-processing efficiency review | Decision briefing',23,WHITE);txt(s,.7,6.35,12,.6,'Michael Farzinpour, PhD  •  December 2026  •  Independent AI-assisted simulation; not official Utah work',15,WHITE)
s=slide('01 | Decision requested','Demonstrate a neutral legislative review process — not a request for an actual appropriation.');block(s,.55,1.7,6,4.9,'Recommendation','Consider a limited validation pilot using authorized, actual agency data. Preserve eligibility criteria and assisted/mail channels. Require quality and access gates before expansion.');block(s,6.8,1.7,5.98,4.9,'Why this matters','The modeled pilot improves timeliness and rework, but even the base fiscal scenario carries ongoing net cost. Do not equate released staff time with cash savings.')
s=slide('02 | Oversight and scope','Public institutional context; no claim that this fictional case is an actual Utah initiative.');block(s,.55,1.7,3.98,4.85,'Legislative role','LFA: fiscal and management analysis. Appropriations oversight uses performance information. See Utah Code 36-12-13 and 63J-1-903/904.');block(s,4.68,1.7,3.98,4.85,'Executive collaboration','GOPB and agency teams: align performance measures, provide efficiency support, validate implementation costs and data.');block(s,8.81,1.7,3.98,4.85,'Audit independence','OLAG may review evaluation results and recommend deeper audit per legislative rule. Do not represent a process review as an audit finding.')
s=slide('03 | Study design and metric charter','Two pilot sites and two comparison sites, 24 weeks; intervention begins week 13.');big(s,.55,1.75,3.0,'Synthetic cases','9,600','2,400 per group-period');big(s,3.75,1.75,3.0,'Fictional sites','4','Nonrandom site assignment');big(s,6.95,1.75,2.9,'Baseline','12 wk','Weeks 1–12');big(s,10.05,1.75,2.73,'Post','12 wk','Weeks 13–24');block(s,.55,3.68,4.0,2.95,'How much?','Case volume and throughput.');block(s,4.68,3.68,4.0,2.95,'How well?','Cycle days, P90, rework, accuracy.');block(s,8.81,3.68,3.97,2.95,'Better off proxy','Accurate decision within 15 days; not population well-being.')
s=slide('04 | Map the workflow before changing it','Lean/DMAIC-inspired exercise; no professional certification implied.'); stages=['Intake','Completeness','Queue','Review','Decision'];
for i,a in enumerate(stages):
 x=.55+i*2.48;rect(s,x,2.05,2.23,1.1,LIGHT);txt(s,x+.12,2.37,2.0,.45,a,19,GREEN,True)
 if i<4:txt(s,x+2.24,2.39,.24,.4,'→',18,GRAY)
block(s,.55,3.55,6,3.1,'Bottleneck hypothesis','Pilot baseline mean queue = 12.12 days versus review = 4.02 days. Investigate incomplete intake and rework; verify with staff observation.');block(s,6.8,3.55,5.98,3.1,'Proposed improvement','Accessible standardized checklist and triage; preserve quality review and all service channels. Control with weekly metrics.')
s=slide('05 | Performance improved in the synthetic pilot','Group means in elapsed days; the intervention is deliberately seeded.');data=CategoryChartData();data.categories=[str(i) for i in range(1,25)];data.add_series('Pilot',[v['mean'] for v in R['weekly'] if v['group']=='Pilot']);data.add_series('Comparison',[v['mean'] for v in R['weekly'] if v['group']=='Comparison']);chart=s.shapes.add_chart(XL_CHART_TYPE.LINE,Inches(.65),Inches(1.6),Inches(8.8),Inches(4.95),data).chart;chart.has_legend=True;chart.legend.position=XL_LEGEND_POSITION.BOTTOM;chart.value_axis.minimum_scale=0;chart.value_axis.maximum_scale=25;chart.value_axis.major_unit=5;chart.series[0].format.line.color.rgb=GREEN;chart.series[1].format.line.color.rgb=GOLD;big(s,9.7,1.8,3.05,'Descriptive DiD','−5.48 d','Mean cycle; not causal');big(s,9.7,3.65,3.05,'Pilot post P90','19.03 d','Tail delays remain')
s=slide('06 | Balanced scorecard','All rates use synthetic cases; satisfaction excludes survey nonrespondents.');big(s,.55,1.72,4.0,'Median cycle','15.77 → 11.23','Days; target ≤12');big(s,4.68,1.72,4.0,'Rework','31.2% → 18.2%','Target ≤20%');big(s,8.81,1.72,3.97,'Accuracy','97.8% → 98.0%','Guardrail ≥97%');big(s,.55,3.62,4.0,'Timely accurate','44.4% → 71.8%','Target ≥70%');big(s,4.68,3.62,4.0,'P90 cycle','24.03 → 19.03','Days; monitor tail');big(s,8.81,3.62,3.97,'Survey response','50.4% → 46.4%','Selection bias remains');txt(s,.55,5.68,12.1,.6,'Interpretation: improvement is constructed into the scenario. Actual impact requires validated, independently collected evidence.',18,GRAY)
s=slide('07 | Fiscal scenarios: capacity ≠ cash','Full-year illustrative expansion; 20,800 cases, $42/hour, $95k setup, $45k recurring.');table=s.shapes.add_table(4,5,Inches(.55),Inches(1.75),Inches(12.23),Inches(2.6)).table;headers=['Scenario','Hours released','Cash savings','Year 1 net cost','Ongoing net cost'];
for j,h in enumerate(headers):table.cell(0,j).text=h
for i,f in enumerate(F,1):
 for j,v in enumerate([f['name'],f"{f['hours']:,.0f}",f"${f['annual_cash']:,.0f}",f"${f['year1_net_cost']:,.0f}",f"${f['ongoing_net_cost']:,.0f}"]):table.cell(i,j).text=v
for i in range(4):
 for j in range(5):
  cell=table.cell(i,j);cell.fill.solid();cell.fill.fore_color.rgb=GREEN if i==0 else LIGHT
  for par in cell.text_frame.paragraphs:
   for r in par.runs:r.font.name='Aptos';r.font.size=Pt(18);r.font.color.rgb=WHITE if i==0 else DARK;r.font.bold=i==0
block(s,.55,4.66,12.23,1.92,'Base case: $115,973 additional year-one cost','Cash realization is assumed (25% base), not validated. Capacity value is not additional savings.')
s=slide('08 | Policy alternatives','Fictional checklist and reporting proposal; no real bill or official fiscal estimate.');block(s,.55,1.7,3.98,4.9,'A | Status quo','No incremental modeled cost. Queue and rework concerns remain.');block(s,4.68,1.7,3.98,4.9,'B | Staged pilot','Test accessibility and performance with real authorized data; validate cash and cost assumptions. Recommended for further study.');block(s,8.81,1.7,3.98,4.9,'C | Full rollout','No validated evidence or reliable full-rollout cost. Defer pending pilot results, counsel review and budget validation.')
s=slide('09 | Implementation and control','Fictional 90-day review; operational owner, finance and analyst share explicit gates.');block(s,.55,1.7,3.98,4.65,'Days 0–30','Confirm authority and data access. Verify baseline, denominator and quality. Charter process and owners.');block(s,4.68,1.7,3.98,4.65,'Days 31–60','Train staff on measure definitions and accessible checklist. Test limited pilot; review weekly exceptions.');block(s,8.81,1.7,3.98,4.65,'Days 61–90','Validate costs with finance. Brief oversight stakeholders. Continue, revise or stop. Pause if accuracy <97% or access deteriorates.')
s=slide('10 | Evidence limits and source register','Use the complete evidence register in the lab; institutional references are distinct from synthetic data.');block(s,.55,1.7,6.0,4.95,'Limits','Four nonrandom fictional sites. Seeded intervention. No causal inference, real outcomes, official fiscal note, demographic equity inference or budget savings. Survey nonresponse and local/revenue costs need review.');block(s,6.8,1.7,5.98,4.95,'Public sources','Utah Code 36-12-13; 63J-1-903/904; JR1-4-603. GOPB performance measures and efficiency resources. Clear Impact RBA and archived EPA Lean starter kit. See linked source register; verify effective statute before reliance.')
p.save(P/'deliverables/legislative_briefing.pptx')
