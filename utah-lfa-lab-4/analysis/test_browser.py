from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path(__file__).resolve().parents[1]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':900});errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.set_content((p/'index.html').read_text());assert page.locator('#modules details').count()==8;assert page.locator('#projection tbody tr').count()==5;assert '$199,865' in page.locator('#totals').inner_text();page.locator('#real').fill('0');assert '$320,000' in page.locator('#totals').inner_text();page.locator('#reset').click();assert '$199,865' in page.locator('#totals').inner_text();
 for d in page.locator('#modules details').all():
  d.locator('summary').click()
  for btn in d.locator('button').all():btn.click();assert btn.get_attribute('aria-pressed')=='true'
  d.locator('summary').click()
 assert not errs,errs;page.evaluate('window.scrollTo(0,0)');page.screenshot(path='/mnt/data/lfa_v4_dashboard_preview.png');b.close()
(p/'analysis/browser_test.txt').write_text('PASS: 8 modules, all 48 response buttons, five-year model, zero cash, reset, no page errors.\n')
