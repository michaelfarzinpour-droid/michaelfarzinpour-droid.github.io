from playwright.sync_api import sync_playwright
from pathlib import Path
import csv,io,json,os,shutil
root=Path(__file__).resolve().parents[1]
checks=[]
def check(name, condition, details=''):
 checks.append({'test':name,'pass':bool(condition),'detail':str(details)});print(('PASS ' if condition else 'FAIL ')+name+' '+str(details),flush=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--single-process','--no-zygote','--disable-software-rasterizer','--disable-background-networking','--disable-features=VizDisplayCompositor'],timeout=7000)
 ctx=b.new_context(viewport={'width':1440,'height':900},accept_downloads=True);page=ctx.new_page();page.set_default_timeout(3500)
 errors=[]; failures=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('response',lambda r:failures.append((r.status,r.url)) if r.status>=400 else None)
 page.set_content((root/'index.html').read_text().replace('<script src="results.js"></script>', '<script>'+ (root/'results.js').read_text()+'</script>'),wait_until='load');text=lambda id:page.locator('#'+id).inner_text();select=lambda id,v:page.locator('#'+id).select_option(label=v)
 check('Dashboard rendered via inline page content',page.title()!='',page.title());check('22 sections',page.locator('section').count()==22,page.locator('section').count());check('50 analytical checks displayed','50/50' in text('validationmetrics'),text('validationmetrics'))
 nav=page.locator('#nav a'); targets=nav.evaluate_all('(els)=>els.map(e=>e.getAttribute("href"))');check('22 generated navigation links',len(targets)==22 and all(page.locator(t).count()==1 for t in targets),len(targets));nav.last.click();check('Navigation scrolls to final module',page.locator(targets[-1]).evaluate('(e)=>Math.abs(e.getBoundingClientRect().top)<250'),page.locator(targets[-1]).evaluate('(e)=>e.getBoundingClientRect().top'))
 combos=0;bad=[]
 for r in ['All','West','South','Midwest','Northeast']:
  select('marketRegion',r)
  for c in ['All','Paint','Tools','Lawn & garden','Building materials','Appliances','Flooring']:
   select('category',c);combos+=1
   if not page.locator('#sharechart svg').count() or 'NaN' in text('sharemetrics'):bad.append((r,c))
 check('All 35 market filter combinations',combos==35 and not bad,bad)
 combos=0;bad=[];small=0
 for s in ['All','DIY','Pro','DIFM']:
  select('segment',s)
  for c in ['All','Store','Web','App']:
   select('channel',c)
   for r in ['All','West','South','Midwest','Northeast']:
    select('region',r);combos+=1
    if 'suppressed' in text('cutnote'):
     small+=1
     if text('customerstats').strip():bad.append((s,c,r,'not suppressed'))
    elif not text('customerstats').strip() or 'NaN' in text('customerstats'):bad.append((s,c,r))
 check('All 80 customer filter combinations',combos==80 and not bad,f'suppressed cuts: {small}; errors: {bad}')
 for s in ['All','DIY','Pro','DIFM']:
  select('weighted5',s);check('Weighted filter '+s,'effective n' in text('weightedResult5') and 'NaN' not in text('weightedResult5'),text('weightedResult5'))
 check('Default pilot economics','$28,325' in text('econmetrics'),text('econmetrics'));page.locator('#cost').fill('200000');check('Negative pilot economics','does not clear cost' in text('econnote'),text('econnote'));page.locator('#users').fill('');check('Empty economics input validation','Enter valid' in text('econnote'));page.locator('#users').fill('50000');page.locator('#margin').fill('45');page.locator('#cost').fill('70000');
 for s,expected in [('A','Highest eligible'),('B','Fails mandatory privacy'),('C','Eligible lower-cost')]:
  select('supplierChoice',s);check('Supplier '+s,expected in text('supplierResult'),text('supplierResult'))
 for v,expected in [('8000','Within budget'),('10000','Escalate'),('-1','Enter a valid')]:
  page.locator('#change5').fill(v);check('Budget change '+v,expected in text('budgetResult5'),text('budgetResult5'))
 page.locator('#change5').fill('8000')
 choices=[1,1,2,0,1,2,1,2,1,1,1,1,1,1,1]
 for i,v in enumerate(choices):page.locator('#case'+str(i)).select_option(str(v))
 check('All 15 recommended decisions','15 of 15' in text('score') and '15 aligned' in text('score'),text('score'))
 page.locator('#case0').select_option('0');check('Incorrect decision feedback','Reconsider' in text('feedback0') and '14 aligned' in text('score'),text('score'))
 try:
  with page.expect_download(timeout=2500) as d:page.locator('#export').click()
  download=d.value;rows=list(csv.reader(open(download.path())));check('CSV export works',len(rows)==16 and rows[1][-1]=='No' and rows[2][-1]=='Yes',download.suggested_filename)
 except Exception as e:
  print('UNVERIFIED CSV download: '+str(e).splitlines()[0],flush=True)
  page.evaluate("""() => {window.csvBlob=null; const orig=URL.createObjectURL;URL.createObjectURL=function(blob){window.csvBlob=blob;return orig.call(URL,blob)}}""");page.locator('#export').click();data=page.evaluate('async()=>await window.csvBlob.text()');rows=list(csv.reader(io.StringIO(data)));check('CSV generated in browser',len(rows)==16 and rows[1][-1]=='No' and rows[2][-1]=='Yes',str(len(rows)))
 page.locator('#reset').click();check('Scenario reset','0 of 15' in text('score') and text('feedback0')=='',text('score'))
 links=page.locator('a[href]').evaluate_all('(els)=>[...new Set(els.map(e=>e.getAttribute("href")))].filter(x=>!x.startsWith("#")&&!x.startsWith("http"))');bad=[]
 for l in links:
  r=(root/l); 
  if not r.is_file() or not r.stat().st_size:bad.append(l)
 check('All local resource files exist',not bad,f'{len(links)} links; {bad}')
 page.evaluate('window.scrollTo(0,0);document.querySelector(".sidebar").scrollTop=0');page.screenshot(path=str(root/'tests/browser_desktop.png'));check('Desktop no document horizontal overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'))
 page.set_viewport_size({'width':390,'height':844});page.evaluate('window.scrollTo(0,0);document.querySelector(".sidebar").scrollTop=0');page.screenshot(path=str(root/'tests/browser_mobile.png'));check('Mobile no document horizontal overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),page.evaluate('({scroll:document.documentElement.scrollWidth,width:innerWidth})'))
 select('segment','All');page.locator('#segment').focus();page.keyboard.press('ArrowDown');page.keyboard.press('Enter');page.keyboard.press('Tab');check('Keyboard select navigation',page.locator('#segment').input_value()=='DIY',page.locator('#segment').input_value())
 page2=page.context.new_page();page2.on('pageerror',lambda e:errors.append(str(e)));page2.set_content((root/'executive_readout.html').read_text(),wait_until='load');check('Executive HTML opens',len(page2.locator('body').inner_text())>1000,page2.title());page3=page.context.new_page();page3.on('pageerror',lambda e:errors.append(str(e)));page3.set_content((root/'index.html').read_text().replace('<script src="results.js"></script>', '<script>'+ (root/'results.js').read_text()+'</script>'),wait_until='load');check('Dashboard initializes in fresh tab','50/50' in page3.locator('#validationmetrics').inner_text())
 check('No uncaught JavaScript errors',not errors,errors);print('TOTAL',sum(x['pass'] for x in checks),len(checks),flush=True);b.close()
(root/'tests/browser_results.json').write_text(json.dumps(checks,indent=2))
assert all(x['pass'] for x in checks)
