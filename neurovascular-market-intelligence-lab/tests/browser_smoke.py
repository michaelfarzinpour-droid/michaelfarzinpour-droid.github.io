"""Requires playwright and a Chromium browser; test local file dashboard."""
from playwright.sync_api import sync_playwright
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':1000}); errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((ROOT/'index.html').as_uri());page.wait_for_selector('#content .kpi')
 assert '395.2M' in page.locator('#content').inner_text()
 page.screenshot(path='/tmp/neurovascular_overview.png',full_page=True)
 page.select_option('#scenario','Expansion');assert '858.1M' in page.locator('#content').inner_text()
 page.select_option('#region','West');assert '197.4M' in page.locator('#content').inner_text()
 page.select_option('#region','All regions');page.select_option('#scenario','Base')
 page.click('[data-tab=sizing]');before=page.locator('#size-results').inner_text();page.locator('#a-lvo').fill('.30');assert page.locator('#size-results').inner_text()!=before;page.click('#reset');assert '395.2M' in page.locator('#size-results').inner_text()
 page.click('[data-tab=forecast]');assert page.locator('table tbody tr').count()==6
 page.click('[data-tab=competitive]');assert page.locator('table tbody tr').count()==6;page.select_option('#company','Penumbra');assert page.locator('table tbody tr').count()==3
 page.click('[data-tab=segments]');assert page.locator('table tbody tr').count()==72;page.select_option('#segment','Thrombectomy-capable proxy');assert page.locator('table tbody tr').count()==24
 page.click('[data-tab=reimbursement]');a=page.locator('#reimb-results').inner_text();page.fill('#r-BaseOperating','8000');assert page.locator('#reimb-results').inner_text()!=a
 page.screenshot(path='/tmp/neurovascular_reimbursement.png',full_page=True)
 for tab in ['research','repository','strategy','powerbi']:page.click(f'[data-tab={tab}]');assert page.locator('#content').inner_text().strip()
 for link in page.locator('a[download]').all():
  h=link.get_attribute('href')
  assert (ROOT/h).exists(),h
 page.set_viewport_size({'width':390,'height':844});page.click('[data-tab=overview]');page.screenshot(path='/tmp/neurovascular_mobile.png',full_page=True)
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'horizontal overflow'
 assert not errors,errors
 b.close()
 print('PASS: 10 module navigations, scenario/region controls, sizing/reset, forecast table, company filter, segmentation filter, reimbursement calculator, download targets, mobile overflow, no JS exceptions.')
