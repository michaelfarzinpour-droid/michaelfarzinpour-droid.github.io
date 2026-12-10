from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path(__file__).resolve().parents[1]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1280,'height':900}); errors=[]; page.on('pageerror',lambda e:errors.append(str(e))); page.set_content((p/'index.html').read_text()); assert '11.2' in page.locator('#kpis').inner_text(); page.select_option('#group','Pilot Baseline'); assert '15.8' in page.locator('#kpis').inner_text(); page.get_by_role('button',name='Fiscal model',exact=True).click(); assert '$115,973' in page.locator('#fresults').inner_text(); page.locator('#i_realization').evaluate('(e)=>{e.value=0;e.dispatchEvent(new Event("input"))}');assert '$140,000' in page.locator('#fresults').inner_text(); page.get_by_role('button',name='Decision lab',exact=True).click();
 for i in range(16):
  page.select_option('#module',str(i)); page.locator('.choice').nth(0).click(); assert page.locator('#feedback').inner_text()
 assert '16 / 16' in page.locator('#progress').inner_text();page.get_by_role('button',name='Evidence & QA',exact=True).click();assert page.locator('#qa').get_by_text('PASS',exact=True).count()==12;assert not errors,errors;page.get_by_role('button',name='Performance dashboard',exact=True).click();page.select_option('#group','Pilot Post');page.screenshot(path='/mnt/data/lfa_dashboard_preview.png',full_page=True);b.close()
print('PASS: group filtering, baseline KPI, fiscal default and input, 16 scenarios, evidence and 12 QA entries; no JS errors')
