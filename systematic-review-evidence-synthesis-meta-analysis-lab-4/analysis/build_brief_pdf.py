from pathlib import Path
import json
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor,white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.utils import ImageReader
R=Path(__file__).resolve().parents[1];O=R/'outputs';r=json.loads((O/'results.json').read_text());p=r['public'];a=p['two_level'];m=p['nested'];k=r['mock']['flow'];q=len(r['qa'])
path=R/'docs/DECISION_BRIEF.pdf';c=canvas.Canvas(str(path),pagesize=letter)
c.setTitle('Evidence Synthesis & Meta-Analysis Lab - Decision Brief');c.setAuthor('Independent AI-assisted portfolio project')
W,H=letter;navy=HexColor('#132e43');teal=HexColor('#087d78');ink=HexColor('#203447');muted=HexColor('#526b78');pale=HexColor('#eaf4f2');line=HexColor('#dce6e9')
def para(text,x,top,w,size=10.5,color=ink,leading=None,bold=False):
    s=ParagraphStyle('p',fontName='Helvetica-Bold' if bold else 'Helvetica',fontSize=size,leading=leading or size*1.28,textColor=color)
    p=Paragraph(text,s);_,h=p.wrap(w,1000);p.drawOn(c,x,top-h);return top-h
def f(x):return f'{x:.3f}'
c.setFillColor(navy);c.rect(0,H-137,W,137,fill=1,stroke=0)
para('INDEPENDENT RESEARCH PORTFOLIO  |  DECEMBER 15, 2026',42,H-24,528,9,HexColor('#b9e6dc'),bold=True)
para('Evidence Synthesis &amp; Meta-Analysis',42,H-44,528,25,white,leading=30,bold=True)
para('Decision briefing: how district dependence changes the interpretation of historical education evidence',42,H-84,528,12,HexColor('#d9edf0'))
top=H-151
for x,n,label in [(42,'56','Published estimates'),(218,'11','District clusters'),(394,f(m['estimate']),'Nested SMD')]:
    c.setFillColor(pale);c.roundRect(x,top-57,165,57,7,fill=1,stroke=0);para(n,x+11,top-7,143,24,teal,bold=True);para(label,x+11,top-35,143,9,muted)
top-=69
top=para('The finding',42,top,528,14,navy,bold=True)-5
top=para(f'Treating school estimates as independent produced a pooled effect of <b>{f(a["estimate"])}</b> (95% CI {f(a["lo"])} to {f(a["hi"])}). Accounting for school estimates nested within districts produced <b>{f(m["estimate"])}</b> ({f(m["lo"])} to {f(m["hi"])}). The simple district-count t sensitivity crosses zero.',42,top,528)-8
# Fit chart proportionately, width/height cap
im=ImageReader(str(O/'public_model_comparison.png'));iw,ih=im.getSize();scale=min(510/iw,195/ih);w,h=iw*scale,ih*scale;c.drawImage(im,42+(528-w)/2,top-h,width=w,height=h,mask='auto');top-=h+8
top=para('Decision recommendation',42,top,528,14,navy,bold=True)-5
top=para(f'The approximate new-school/new-district prediction interval is {f(m["prediction_lo"])} to {f(m["prediction_hi"])}. <b>Do not recommend calendar change on this historical sample alone.</b> Conduct a current, protocol-guided review of primary studies, design-specific appraisal and local applicability before considering an evaluation pilot.',42,top,528)-11
c.setFillColor(HexColor('#fff5dc'));c.roundRect(42,top-75,528,75,7,fill=1,stroke=0)
para('SEPARATE SIMULATION  |  REVIEW OPERATIONS',54,top-8,504,9,HexColor('#895a16'),bold=True)
para(f'{k["identified"]} fictional records → {k["screened"]} screened → {k["included_qualitative"]} eligible → {k["quantitative"]} calculable effects. The scripted workflow demonstrates review reconciliation, extraction QA and methodological flagging; it does not provide real tutoring evidence. {q} executable checks passed.',54,top-24,504,10,ink)
top-=86
top=para('Source: Konstantopoulos (2011), <i>Research Synthesis Methods</i>, doi:10.1002/jrsm.35; metadat documented example. Python executed; R companion not executed. No primary review, AIR affiliation or official WWC rating claimed. AI-assisted portfolio prototype.',42,top,528,8.5,muted)
assert top>29,top
c.setStrokeColor(line);c.line(42,27,570,27);para('RESEARCH BRIEF  •  VERSION 1.0',42,20,528,8,muted);c.showPage();c.save();print(path)
