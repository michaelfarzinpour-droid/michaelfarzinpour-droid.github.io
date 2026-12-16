from pathlib import Path
import json
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor,white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.utils import ImageReader
R=Path(__file__).resolve().parents[1];O=R/'outputs/v3';v=json.loads((O/'results.json').read_text());g=v['guide'];w=v['writing']
path=R/'docs/DECISION_BRIEF_V3.pdf';c=canvas.Canvas(str(path),pagesize=letter);c.setTitle('Evidence Synthesis Lab 3.0 - Decision Brief');c.setAuthor('Independent AI-assisted portfolio work sample prepared for Michael Farzinpour')
W,H=letter;navy=HexColor('#132e43');teal=HexColor('#087d78');ink=HexColor('#203447');muted=HexColor('#526b78');pale=HexColor('#eaf4f2');line=HexColor('#dce6e9');gold=HexColor('#895a16')
def para(text,x,top,width,size=10.5,color=ink,leading=None,bold=False):
    st=ParagraphStyle('p',fontName='Helvetica-Bold' if bold else 'Helvetica',fontSize=size,leading=leading or size*1.28,textColor=color)
    p=Paragraph(text,st);_,h=p.wrap(width,1000);p.drawOn(c,x,top-h);return top-h
def header(title,sub):
    c.setFillColor(navy);c.rect(0,H-115,W,115,fill=1,stroke=0)
    para('INDEPENDENT RESEARCH PORTFOLIO  |  VERSION 3.0  |  DEC 15, 2026',42,H-18,528,9,HexColor('#b9e6dc'),bold=True)
    para(title,42,H-38,528,23,white,leading=26,bold=True)
    para(sub,42,H-76,528,11,HexColor('#d9edf0'))
def footer(page):
    c.setStrokeColor(line);c.line(42,30,570,30);para(f'EVIDENCE SYNTHESIS LAB 3.0  |  AI-ASSISTED WORK SAMPLE  |  {page}/2',42,23,528,8,muted)
def chart(name,top,max_h):
    im=ImageReader(str(O/name));iw,ih=im.getSize();scale=min(528/iw,max_h/ih);width,height=iw*scale,ih*scale;c.drawImage(im,42+(528-width)/2,top-height,width=width,height=height,mask='auto');return top-height
def kpis(top,vals):
    for idx,(n,label) in enumerate(vals):
        x=42+idx*176;c.setFillColor(pale);c.roundRect(x,top-53,165,53,7,fill=1,stroke=0);para(n,x+10,top-6,145,21,teal,bold=True);para(label,x+10,top-31,145,8.5,muted)
    return top-65
header('A complete bounded evidence table','WWC 2021 mathematics practice guide | Recommendation 6')
top=kpis(H-129,[('27','Published study rows'),('56','Study-domain effect entries'),('9 / 9','Domain counts reconciled')])
top=para('What was extracted',42,top,528,13.3,navy,bold=True)-4
top=para('Every row of Table C.14 (printed pp. 122–129) was transcribed into linked study and outcome records. WWC’s source judgments comprise 21 without reservations and six with reservations. The guide’s Table C.13 published summaries are shown below; they were not independently re-estimated.',42,top,528,10.3)-5
top=chart('wwc_rec6_domains.png',top,235)-8
c.setFillColor(HexColor('#fff4df'));c.roundRect(42,top-70,528,70,7,fill=1,stroke=0)
para('Unresolved sample-size reconciliation',54,top-7,504,11,gold,bold=True)
para('The table’s maximum-N values sum to 4,331; the narrative reports 4,336 students and 403 schools. The difference remains unresolved. Neither count is independently verified; maximum N may differ from outcome-specific N.',54,top-25,504,10)
top-=80
top=para('Interpretive boundary',42,top,528,13.3,navy,bold=True)-4
top=para('Different domains and multicomponent interventions may involve the same samples. Without suitable effect variances or independent study-level re-extraction, do not pool the domain rows, infer an isolated timed-activity effect, or assign new WWC ratings.',42,top,528,10.3)-8
top=para('Source: WWC 2021006 (March 2021), Appendix C, Tables C.13–C.14. AI-assisted transcription; independent human verification pending. This is a bounded published-table exercise, not a new systematic review.',42,top,528,8.5,muted);assert top>38,top
footer(1);c.showPage()
header('When missing evidence matters','Writing-to-learn historical benchmark | separate from WWC guide')
top=kpis(H-129,[('0.222','Observed REML mean (48 effects)'),('0.0095','Nominal Egger p; exploratory'),('93 / 93','Executed checks across versions')])
top=para('Missing-evidence stress test',42,top,528,13.3,navy,bold=True)-4
top=para('27 scenarios refit the writing-to-learn dataset with hypothetical added effects (0, −0.10, −0.20) and the median observed variance. The first tested interval including zero occurred at 30 added effects of −0.20 and 60 of −0.10. No tested null-only scenario crossed zero up to 100 additions.',42,top,528,10.3)-5
top=chart('writing_missing_evidence.png',top,205)-8
top=para('Additional robustness checks',42,top,528,13.3,navy,bold=True)-4
top=para('An independent Python score-root REML formulation reproduced V2 mean and heterogeneity. Proxy author-year group deletion yielded means .200–.232. Missing-duration scenarios yielded slopes .0125–.0154 per week. An exploratory Egger intercept was 1.310 (95% CI .336 to 2.283); SMD–SE dependence and heterogeneity preclude treating it as proof of publication bias.',42,top,528,10.3)-10
top=para('Decision: investigate the evidence base before using a pooled estimate as a policy recommendation. Confirm primary sources, study overlap, design and variance; register a search, independently screen and extract, and document uncertainties.',42,top,528,10.5,teal,bold=True)-8
top=para('Source: Bangert-Drowns et al. (2004), metadat/weightr. Scenarios are invented sensitivity inputs, not recovered studies or a formal correction. R execution and independent human source checks remain pending. Prior V2 six unresolved web results remain pending; synthetic training track remains distinct.',42,top,528,8.5,muted);assert top>38,top
footer(2);c.showPage();c.save();print(path)
