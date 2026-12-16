from pathlib import Path
import json
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor,white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.utils import ImageReader
R=Path(__file__).resolve().parents[1];O=R/'outputs/v4';v=json.loads((O/'results.json').read_text());p=v['primary'];path=R/'docs/DECISION_BRIEF_V4.pdf'
c=canvas.Canvas(str(path),pagesize=letter);c.setTitle('Evidence Synthesis Lab 4.0 - Decision Brief');c.setAuthor('Independent AI-assisted portfolio work sample prepared for Michael Farzinpour')
W,H=letter;navy=HexColor('#132e43');teal=HexColor('#087d78');ink=HexColor('#203447');muted=HexColor('#526b78');pale=HexColor('#eaf4f2');line=HexColor('#dce6e9');gold=HexColor('#895a16')
def para(text,x,top,w,size=10.5,color=ink,leading=None,bold=False):
    st=ParagraphStyle('p',fontName='Helvetica-Bold' if bold else 'Helvetica',fontSize=size,leading=leading or size*1.28,textColor=color)
    a=Paragraph(text,st);_,h=a.wrap(w,1000);a.drawOn(c,x,top-h);return top-h
def header(title,sub):
    c.setFillColor(navy);c.rect(0,H-115,W,115,fill=1,stroke=0)
    para('INDEPENDENT RESEARCH PORTFOLIO  |  VERSION 4.0  |  DEC 15, 2026',42,H-18,528,9,HexColor('#b9e6dc'),bold=True)
    para(title,42,H-38,528,23,white,leading=26,bold=True)
    para(sub,42,H-76,528,11,HexColor('#d9edf0'))
def footer(page):
    c.setStrokeColor(line);c.line(42,30,570,30);para(f'EVIDENCE SYNTHESIS LAB 4.0  |  AI-ASSISTED WORK SAMPLE  |  {page}/2',42,23,528,8,muted)
def chart(name,top,max_h):
    im=ImageReader(str(O/name));iw,ih=im.getSize();sc=min(528/iw,max_h/ih);width,height=iw*sc,ih*sc;c.drawImage(im,42+(528-width)/2,top-height,width=width,height=height,mask='auto');return top-height
def kpis(top,vals):
    for i,(num,label) in enumerate(vals):
        x=42+i*176;c.setFillColor(pale);c.roundRect(x,top-53,165,53,7,fill=1,stroke=0);para(num,x+10,top-6,145,21,teal,bold=True);para(label,x+10,top-31,145,8.5,muted)
    return top-65
header('Primary-report arithmetic synthesis','First-grade supplemental tutoring | bounded WWC guide-derived frame')
top=kpis(H-129,[('27','Published guide rows screened'),('3','Apparent trial families analyzed'),('2','Candidate full reports pending')])
top=para('Question and bounded search',42,top,528,13.3,navy,bold=True)-4
top=para('All 27 Recommendation 6 rows were screened; eight covered grade 1. Three were excluded by intervention, comparator or allocation, three contributed direct arithmetic results, and two await full-text extraction. This is not an exhaustive or registered systematic review.',42,top,528,10.3)-8
top=chart('primary_forest.png',top,232)-8
top=para('What the selected evidence supports',42,top,528,13.3,navy,bold=True)-4
top=para('The three adjusted contrasts yield REML SMD 0.685 (modified HKSJ 95% CI 0.229 to 1.141); heterogeneity estimate tau²=0.0199. Studies used direct arithmetic outcomes, but variances are reconstructed approximately from model test statistics conditional on the source standardization denominator.',42,top,528,10.3)-9
c.setFillColor(HexColor('#fff4df'));c.roundRect(42,top-70,528,70,7,fill=1,stroke=0)
para('Study-family deduplication',54,top-7,504,11,gold,bold=True);para('The 2019 Fuchs, Fuchs & Gilbert paper explicitly reanalyzes the 2013 trial. It is a substitution sensitivity only. Fuchs, Seethaler et al. (2019 guide manuscript, 2021 journal) is a different reported trial design; overlap with 2013 is not definitively excluded.',54,top-25,504,9.8);top-=80
top=para('Sources: Bryant et al. (2011), Table 5; Fuchs, Geary et al. (2013), Tables 3–5; Fuchs, Seethaler et al. (2021), manuscript Tables 1 and 3; Fuchs, Fuchs & Gilbert (2019), Table 1. Full links and cautions in the report. AI-assisted extraction; independent verification pending.',42,top,528,8.3,muted);assert top>38,top
footer(1);c.showPage()
header('Interpret the mean with restraint','Sensitivity, source appraisal and research governance')
top=kpis(H-129,[('12','Executed synthesis specifications'),('800','Summed contrast N; not unique N'),('117 / 117','Cumulative executable checks')])
top=para('When the estimand or sample changes',42,top,528,13.3,navy,bold=True)-4
top=chart('primary_sensitivity.png',top,250)-7
top=para('All leave-one-family-out intervals include zero; with only two families in each refit, small-sample uncertainty is substantial. Replacing speeded practice with nonspeeded practice or arithmetic fluency with broader computation changes the estimand. Neither is extra evidence from an independent trial.',42,top,528,10.2)-12
top=para('Quality and unresolved evidence',42,top,528,13.3,navy,bold=True)-4
top=para('Two primary reports (Fuchs 2005 and Powell & Driver 2015) remain pending. Reported sample flow in Bryant 2011 and the 2019 guide manuscript does not fully reconcile; discrepancies are retained for source verification. The lab does not assign new WWC ratings or treat approximate reconstructed intervals as exact.',42,top,528,10.2)-10
top=para('Decision: use the work sample to demonstrate source tracing and sensitivity analysis, not to make an intervention-wide recommendation. Obtain all eligible reports, confirm study overlap and outcome data, independently double extract and rerun design-appropriate methods.',42,top,528,10.5,teal,bold=True)-8
top=para('Python executed, including two REML formulations; R companion not executed. Node mock-DOM logic tested, full browser rendering and human source review pending. Prior historical and synthetic tracks remain separate. No AIR or WWC affiliation.',42,top,528,8.5,muted);assert top>38,top
footer(2);c.showPage();c.save();print(path)
