from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import csv
from pathlib import Path
w=Workbook();w.remove(w.active)
for name,fn in [('Scenarios','scenario_summary.csv'),('CEC observations','cec_observations.csv'),('Oversight','oversight.csv'),('Hourly reference','hourly_reference.csv')]:
 s=w.create_sheet(name)
 for i,row in enumerate(csv.reader(open(fn))):
  vals=[]
  for x in row:
   try: vals.append(float(x) if '.' in x or 'e-' in x else int(x))
   except ValueError: vals.append(x)
  s.append(vals)
 for c in s[1]: c.fill=PatternFill('solid',fgColor='103843');c.font=Font(color='FFFFFF',bold=True)
 s.freeze_panes='A2';s.auto_filter.ref=s.dimensions
 for j,c in enumerate(s[1],1): s.column_dimensions[get_column_letter(j)].width=min(50,max(15,len(str(c.value))+3))
 if name=='Oversight':
  s.cell(1,9,'Review status')
  for i in range(2,s.max_row+1):s.cell(i,9,f'=IF(F{i}>E{i},"Schedule risk",IF(G{i}="Missing","Evidence gap",IF(AND(G{i}="Verified",D{i}=C{i}),"Verified online","Monitor")))')
  s.column_dimensions['I'].width=24
 if name=='Hourly reference':
  s.cell(1,13,'Balance residual')
  for i in range(2,s.max_row+1):s.cell(i,13,f'=C{i}+E{i}+G{i}+H{i}+I{i}-B{i}-D{i}-J{i}')
  s.column_dimensions['M'].width=19
  # header positions: hour load clean charge discharge soc imports gas unserved curtailment cost emissions
s=w.create_sheet('Review',0)
for row in [('Reference QA','Value'),('Rows','=COUNTA(\'Hourly reference\'!A2:A8761)'),('Balance errors','=COUNTIF(\'Hourly reference\'!M2:M8761,">0.000001")+COUNTIF(\'Hourly reference\'!M2:M8761,"<-0.000001")'),('Contracted MW','=SUM(Oversight!C2:C9)'),('Verified MW','=SUM(Oversight!D2:D9)'),('Schedule risk MW','=SUMIF(Oversight!I2:I9,"Schedule risk",Oversight!C2:C9)'),('Clean build unserved MWh change','=Scenarios!D3-Scenarios!D2'),('Warning','Synthetic scenario inputs; CEC observations separate. Not a regulatory determination.')]:s.append(row)
s.column_dimensions['A'].width=36;s.column_dimensions['B'].width=90
for c in s[1]:c.fill=PatternFill('solid',fgColor='103843');c.font=Font(color='FFFFFF',bold=True)
w.save('planning_workbook.xlsx')
