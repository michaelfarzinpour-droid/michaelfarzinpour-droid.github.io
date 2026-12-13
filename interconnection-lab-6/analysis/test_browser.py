from pathlib import Path
from playwright.sync_api import sync_playwright
import json,itertools, re
P=Path(__file__).resolve().parents[1];r=json.loads((P/'analysis/results.json').read_text());cases=json.loads((P/'data/cases.json').read_text());checks=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((P/'index.html').read_text(),wait_until='load');
 for i,c in enumerate(cases):
  assert c['title']==page.locator('#caseTitle').inner_text();page.locator('.choice').nth(c['answer']).click();assert page.locator('#feedback').inner_text().startswith('Correct.');
  if i<29:page.locator('#next').click()
 assert '30 correct' in page.locator('#score').inner_text();checks.append('30 decision exercises and feedback')
 with page.expect_download() as dl:page.locator('#export').click()
 assert len(json.loads(Path(dl.value.path()).read_text()))==30;checks.append('decision export')
 page.locator('#reset').click();assert '0 answered' in page.locator('#score').inner_text();checks.append('reset')
 keys=['load_multiplier','limit_multiplier','solar_multiplier','cost_multiplier']
 for x in r['sensitivity']:
  for k in keys:page.select_option('#'+k,str(x[k]).rstrip('0').rstrip('.') if x[k]!=1 else '1')
  assert f"{x['candidates']:,} candidates" in page.locator('#stress').inner_text()
 checks.append('81 sensitivity selections')
 for x in r['summary']:
  page.select_option('#profile',x['policy']);assert len(page.locator('#plot polyline').get_attribute('points').split())==24
 checks.append('6 hourly profile selections')
 links=page.locator('a').evaluate_all('(as)=>as.map(a=>a.getAttribute("href"))');local=[x for x in links if not x.startswith(('https:','#'))];assert all((P/x).is_file() for x in local);checks.append(f'{len(local)} local links verified');assert not errors,errors;checks.append('no browser page errors');page.screenshot(path='/mnt/data/lab6_browser_preview.png',full_page=False);b.close()
(P/'analysis/browser_validation.json').write_text(json.dumps(checks,indent=2));print(checks)
