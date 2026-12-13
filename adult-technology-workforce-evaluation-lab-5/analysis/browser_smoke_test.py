from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path(__file__).resolve().parents[1]; errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--allow-file-access-from-files'],headless=True); page=b.new_page(viewport={'width':1440,'height':1000});page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((p/'index.html').read_text().replace('<script src="data/browser_data.js"></script>', '<script>'+ (p/'data/browser_data.js').read_text()+'</script>'));page.wait_for_selector('#metrics');assert page.locator('#nav button').count()==20; assert '12,000' in page.locator('#metrics').inner_text();page.locator('#f0').select_option('West');assert '12,000' not in page.locator('#metrics').inner_text();page.locator('#f0').select_option(''); total=0; clicks=0
 for i in range(1,20):
  page.locator('#nav button').nth(i).click();buttons=page.locator('.choices button');count=buttons.count();assert count%3==0;total+=count//3
  for j in range(count):buttons.nth(j).click();clicks+=1;assert page.locator('.feedback').count()>0
 assert total==40 and clicks==120 and not errors,(total,clicks,errors)
 page.locator('#nav button').nth(16).click();page.set_content((p/'briefing.html').read_text());assert page.locator('article').count()==40; b.close()
print('20 modules, 40 decision prompts, 120 choice clicks, dashboard filter, 40 slides; no browser errors')
