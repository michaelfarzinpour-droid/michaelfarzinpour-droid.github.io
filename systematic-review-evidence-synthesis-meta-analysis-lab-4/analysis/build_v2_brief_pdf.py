from pathlib import Path
import json
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor,white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.utils import ImageReader
R=Path(__file__).resolve().parents[1];O=R/'outputs';r=json.loads((O/'results.json').read_text());a=json.loads((O/'v2/advanced_results.json').read_text());s=json.loads((O/'v2/wwc_map_results.json').read_text());w=a['writing'];m=r['public']['nested'];cr=a['calendar_cr2'];j=a['calendar_jackknife']
path=R/'docs/DECISION_BRIEF_V2.pdf';c=canvas.Canvas(str(path),pagesize=letter);c.setTitle('Evidence Synthesis & Meta-Analysis Lab 2.0 - Decision Brief');c.setAuthor('Independent AI-assisted portfolio work sample prepared for Michael Farzinpour')
W,H=letter;navy=HexColor('#132e43');teal=HexColor('#087d78');ink=HexColor('#203447');muted=HexColor('#526b78');pale=HexColor('#eaf4f2');line=HexColor('#dce6e9');gold=HexColor('#895a16')
def f(x,d=3):return f'{x:.{d}f}'
def para(text,x,top,w,size=10.5,color=ink,leading=None,bold=False):
    st=ParagraphStyle('p',fontName='Helvetica-Bold' if bold else 'Helvetica',fontSize=size,leading=leading or size*1.28,textColor=color)
    p=Paragraph(text,st);_,h=p.wrap(w,1000);p.drawOn(c,x,top-h);return top-h
def header(title,sub):
    c.setFillColor(navy);c.rect(0,H-118,W,118,fill=1,stroke=0)
    para('INDEPENDENT RESEARCH PORTFOLIO  |  VERSION 2.0  |  DEC 15, 2026',42,H-20,528,9,HexColor('#b9e6dc'),bold=True)
    para(title,42,H-39,528,24,white,leading=27,bold=True)
    para(sub,42,H-74,528,11.5,HexColor('#d9edf0'))
def footer(page):
    c.setStrokeColor(line);c.line(42,30,570,30);para(f'EVIDENCE SYNTHESIS LAB 2.0  |  AI-ASSISTED WORK SAMPLE  |  {page}/2',42,23,528,8,muted)
def chart(name,top,max_h):
    im=ImageReader(str(O/'v2'/name));iw,ih=im.getSize();scale=min(520/iw,max_h/ih);width,height=iw*scale,ih*scale;c.drawImage(im,42+(528-width)/2,top-height,width=width,height=height,mask='auto');return top-height
def kpis(top,vals):
    for idx,(n,label) in enumerate(vals):
        x=42+idx*176;c.setFillColor(pale);c.roundRect(x,top-52,165,52,7,fill=1,stroke=0);para(n,x+11,top-6,143,21,teal,bold=True);para(label,x+11,top-31,143,8.5,muted)
    return top-62
header('Two education meta-analysis benchmarks','How robust inference and moderator analysis affect interpretation')
top=kpis(H-130,[('104','Published effects, separately modeled'),('11','Calendar district clusters'),('61/61','Executable checks passed')])
top=para('1. Calendar benchmark | small-sample inference',42,top,528,13.2,navy,bold=True)-4
top=para(f'The nested estimate was {f(m["estimate"])} (normal 95% CI {f(m["lo"])} to {f(m["hi"])}). CR2 yields the same estimate, but interval {f(cr["lo"][0],4)} to {f(cr["hi"][0],4)} (df {f(cr["df"][0],2)}, p={f(cr["p"][0],4)}). A refit jackknife narrowly excludes zero. Do not choose a preferred test based on significance.',42,top,528,10.2)-6
top=chart('calendar_cr2.png',top,146)-9
top=para('2. Writing-to-learn benchmark | heterogeneity and scope',42,top,528,13.2,navy,bold=True)-4
top=para(f'The 48-effect REML mean was {f(w["reml"]["beta"][0])}, 95% normal CI {f(w["reml"]["normal_lo"][0])} to {f(w["reml"]["normal_hi"][0])}, I²={f(w["reml"]["I2"],1)}%. The approximate prediction interval spans {f(w["reml"]["PI"][0])} to {f(w["reml"]["PI"][1])}. The duration coefficient is exploratory ({f(w["length"]["beta"][1],4)} SMD/week); it does not identify a causal dose-response.',42,top,528,10.2)-5
top=chart('writing_models.png',top,146)-8
top=para('Decision: treat historical estimates as methodological benchmarks, not a current intervention endorsement. Independently verify study designs and assess applicability before policy decisions.',42,top,528,10.2,teal,bold=True)-5
top=para('Sources: Konstantopoulos (2011); Bangert-Drowns et al. (2004); metadat and metafor worked examples. CR2 numerically checked against published package outputs. Python executed; local R execution pending.',42,top,528,8,muted)
assert top>38,top
footer(1);c.showPage()
header('Real-source evidence mapping','A transparent, bounded search and review-level extraction demonstration')
top=kpis(H-130,[('25','Captured results, two web queries'),('3 / 9','Candidate study pages opened'),('5 / 10','Review rows / math outcomes')])
top=para('From retrieval to an auditable disposition',42,top,528,13.2,navy,bold=True)-4
top=para('25 returned hits → 10 canonical results after 15 duplicate/fragment removals → 9 candidate study pages plus one contextual practice guide. Three pages opened; six remain unresolved. Do not infer completeness from this relevance-ranked web sample.',42,top,528,10.5)-13
for title,body in [
 ('Math Corps | WWC 94412','Codding et al. (2022): one Standards 4.1 review meets without reservations; another does not meet due to its missing-data procedure. Preserve the separate judgments.'),
 ('Saga | WWC 91083','Guryan et al. (2023): Standards 5.0 source judgment meets without reservations. Primary mathematics test N=1,852, not the page-header N=2,633; the sample comprises boys.'),
 ('Pirate Math | WWC 90512','Powell et al. (2021): two overlapping contrasts under Standards 4.0. Preserve the comparator and flag the domain-heading versus individual outcome ambiguity rather than assume independence.')]:
    c.setFillColor(pale);c.roundRect(42,top-65,528,65,7,fill=1,stroke=0)
    para(title,54,top-8,504,11.2,teal,bold=True)
    end=para(body,54,top-25,504,10,ink);assert end>=top-63,(title,end,top)
    top-=75
top=para('Recommended next steps',42,top,528,13.2,navy,bold=True)-4
top=para('Register a decision-focused protocol; run comprehensive searches; obtain and independently dual-screen original study reports; use the applicable WWC design standards; extract comparable adjusted effects and sampling variances; document overlap and unresolved data before synthesis.',42,top,528,10.5)-12
c.setFillColor(HexColor('#fff4df'));c.roundRect(42,top-58,528,58,7,fill=1,stroke=0)
para('Separate training simulation retained',54,top-8,504,10.5,gold,bold=True);para('300 fictional tutoring records; 36 mock eligible studies; 32 calculable mock effects. No actual human dual-review or substantive tutoring finding.',54,top-25,504,10,ink);top-=68
top=para('Source pages: ies.ed.gov/ncee/WWC/Study/94412, /91083 and /90512. No WWC rating newly assigned. No original systematic review, real-world impact evaluation, certification or AIR affiliation. Remaining candidate pages pending source verification.',42,top,528,8.5,muted)
assert top>38,top
footer(2);c.showPage();c.save();print(path)
