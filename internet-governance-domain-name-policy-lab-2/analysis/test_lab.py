"""Full local Chromium regression suite. Install playwright; playwright install chromium.
Optional CHROMIUM_EXECUTABLE overrides Playwright-managed binary.
Run: python analysis/test_lab.py (from any directory).
Tests local offline app behavior, not external sites or other browser engines.
"""
import csv, io, json, os, tempfile, re, time
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'data/lab.json').read_text())
tasks=data['tasks']; comments=data['comments']
checks=[]
def passed(msg):
    checks.append(msg); print('PASS:',msg,flush=True)
with sync_playwright() as p:
    kwargs={'headless':True,'args':['--no-sandbox']}
    if os.getenv('CHROMIUM_EXECUTABLE'): kwargs['executable_path']=os.environ['CHROMIUM_EXECUTABLE']
    b=p.chromium.launch(**kwargs)
    print('Chromium',b.version,flush=True)
    context=b.new_context(viewport={'width':1440,'height':960},accept_downloads=True,offline=True)
    page=context.new_page()
    errors=[]; page.on('pageerror',lambda err:errors.append(str(err)))
    page.goto((root/'index.html').as_uri())
    names=page.locator('nav button').all_inner_texts()
    assert len(names)==18 and len(set(names))==18
    def nav(name):
        page.get_by_role('button',name=name,exact=True).click()
        assert page.locator('main h1').count()==1, name
        assert page.locator('nav button[aria-current="page"]').inner_text()==name
        assert page.locator('main h1').is_visible()
    def rows(n): assert page.locator('main tbody tr').count()==n,(n,page.locator('main tbody tr').count())
    def download(button,filename,count=None):
        with page.expect_download() as dl: page.get_by_role('button',name=button,exact=True).click()
        d=dl.value; assert d.suggested_filename==filename,(d.suggested_filename,filename)
        assert not d.failure()
        body=Path(d.path()).read_text(encoding='utf-8')
        time.sleep(1.1) # pace downloads to avoid Chromium's rapid-download throttling
        if count is not None:
            assert len(list(csv.DictReader(io.StringIO(body))))==count,(filename,count)
        else: assert body.strip(),filename
        return body
    for width,height in [(1440,960),(768,1024),(390,844),(320,640)]:
        page.set_viewport_size({'width':width,'height':height})
        for name in names:
            nav(name)
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(width,name,page.evaluate('document.documentElement.scrollWidth'))
        passed(f'all 18 navigation screens at {width}×{height}; no viewport overflow')
    page.set_viewport_size({'width':1440,'height':960})
    nav('Overview')
    assert page.locator('.metric strong').all_inner_texts()==['46%','199','35','600']
    page.get_by_role('button',name='Open tracker').click(); assert page.locator('nav button[aria-current="page"]').inner_text()=='Implementation tracker'
    passed('overview KPIs and shortcut')
    nav('Implementation tracker'); rows(240)
    page.locator('#stream').select_option('Registry operations'); rows(40)
    page.locator('#status').select_option('Complete')
    filtered=[t for t in tasks if t['stream']=='Registry operations' and t['status']=='Complete']; rows(len(filtered))
    body=download('Export filtered CSV','synthetic_workstreams_filtered.csv',len(filtered))
    assert {r['id'] for r in csv.DictReader(io.StringIO(body))}=={t['id'] for t in filtered}
    page.locator('#stream').select_option('All'); page.locator('#status').select_option('All'); rows(240)
    passed('implementation filter combinations, reset and exact CSV row IDs')
    nav('Stakeholder consultation'); rows(600)
    page.locator('#group').select_option('Registries'); rows(100)
    stance=page.locator('#stance option').nth(1).inner_text()
    page.locator('#stance').select_option(stance)
    filtered=[c for c in comments if c['group']=='Registries' and c['stance']==stance]; rows(len(filtered))
    download('Export filtered CSV','fictional_consultation_filtered.csv',len(filtered))
    page.locator('#group').select_option('All');page.locator('#stance').select_option('All');rows(600)
    passed('consultation filter combinations, reset and CSV')
    nav('Risk & resources')
    page.locator('#cap').fill('1000'); assert 'Above cap' in page.locator('#costResults').inner_text()
    page.locator('#cont').fill('30'); page.locator('#uplift').fill('10')
    assert page.locator('#contVal').inner_text()=='30%' and page.locator('#upVal').inner_text()=='10%'
    assert '$1,808,621' in page.locator('#costResults').inner_text()
    page.locator('#cap').fill('2000000'); assert 'Headroom' in page.locator('#costResults').inner_text()
    for i in range(4): page.locator(f'#w{i}').fill('0')
    assert 'Select a positive weight' in page.locator('#ranking').inner_text()
    page.locator('#w0').fill('100'); assert '5.00/5' in page.locator('#ranking').inner_text()
    passed('risk budget edge cases, sliders, zero weights and normalized ranking')
    nav('Decision exercises')
    assert page.locator('input[type=radio]').count()==105
    for i in range(35): page.locator(f'input[name=q{i}]').nth(0).check()
    assert '35 attempted' in page.locator('#decisionScore').inner_text()
    assert page.locator('main .feedback').count()==35
    page.reload(); nav('Decision exercises'); assert '35 attempted' in page.locator('#decisionScore').inner_text()
    page.get_by_role('button',name='Reset exercise').click(); assert '0/35' in page.locator('#decisionScore').inner_text()
    assert page.locator('input[type=radio]:checked').count()==0
    passed('all 35 exercises, feedback, reload persistence and reset')
    nav('Briefing & sources')
    # All data and documents must be downloadable as local blobs.
    buttons=page.locator('main button').all_inner_texts(); print('BRIEF BUTTONS',buttons,flush=True)
    for name in buttons:
        print('Testing download:',name,flush=True)
        with page.expect_download(timeout=10000) as dl: page.get_by_role('button',name=name,exact=True).click()
        d=dl.value; assert not d.failure() and Path(d.path()).stat().st_size>0
        time.sleep(1.1)
    assert page.locator('main .source').count()==36
    assert page.locator('main .source a[href^="https://"]').count()==36
    passed(f'all {len(buttons)} briefing/source downloads and 36 HTTPS source links (destination availability not tested)')
    nav('Recommendation traceability'); rows(16)
    page.locator('main select').select_option('Phase 2');rows(14);download('Export','recommendation_traceability.csv',14)
    page.locator('main select').select_option('Phase 1'); rows(2);download('Export','recommendation_traceability.csv',2)
    passed('traceability phase filters and downloads')
    nav('Critical path & dependencies');rows(12);download('Export','critical_path.csv',12)
    page.locator('main input[type=checkbox]').uncheck();rows(240);download('Export','critical_path.csv',240)
    passed('critical-only and all-task views with matching exports')
    nav('RACI & liaison'); rows(6);download('Export RACI','raci_matrix.csv',6)
    passed('RACI matrix and CSV')
    nav('Scenario sensitivity'); rows(27)
    page.locator('main select').select_option('0.8');rows(9);download('Export scenarios','scenario_sensitivity.csv',9)
    page.locator('main input[type=number]').fill('0');page.locator('main input[type=number]').press('Tab')
    assert page.locator('main tbody .pill.warn').count()==9
    passed('scenario filter, budget cap and export')
    nav('Coding reliability'); assert '83.5%' in page.locator('main').inner_text()
    d=download('Export disagreement log','synthetic_coding_disagreements.csv',99)
    assert all(r['theme']!=r['coder_b'] for r in csv.DictReader(io.StringIO(d)))
    passed('coding agreement and exact disagreement register')
    nav('Response & issue register')
    page.locator('main select').select_option('All');rows(600)
    option=page.locator('main select option').nth(1).inner_text();page.locator('main select').select_option(option)
    num=sum(c['disposition']==option for c in comments);rows(num);download('Export','issue_register.csv',num)
    passed('issue disposition and export')
    nav('Language access'); option=page.locator('main select option').nth(1).inner_text();page.locator('main select').select_option(option)
    assert f"{sum(c['language']==option for c in comments)} selected records" in page.locator('main').inner_text()
    passed('language filter and count')
    nav('AI evidence review')
    for i in range(6): page.locator('main input[type=checkbox]').nth(i).check()
    assert '6 / 6 reviewed' in page.locator('main').inner_text()
    d=download('Export review log','ai_review_log.csv',6);assert all(r['disposition']!='Pending' for r in csv.DictReader(io.StringIO(d)))
    page.locator('main input[type=checkbox]').nth(0).uncheck();assert '5 / 6 reviewed' in page.locator('main').inner_text()
    passed('all six AI review toggles, feedback and log')
    nav('Governance escalation')
    for i in range(5): page.locator('main input[type=checkbox]').nth(i).check()
    assert 'All mock checks recorded' in page.locator('main').inner_text()
    page.locator('main input[type=checkbox]').nth(0).uncheck();assert 'Do not recommend' in page.locator('main').inner_text()
    passed('all five gate toggles and caution state')
    nav('90-day planning'); assert page.locator('main .step').count()==4
    local=page.locator('main a[href$=".pptx"]').get_attribute('href')
    assert (root/local).is_file()
    with page.expect_download() as dl: page.locator('main a[href$=".pptx"]').click()
    assert Path(dl.value.path()).read_bytes()==(root/local).read_bytes()
    passed('90-day planning and byte-identical PowerPoint download')
    nav('Overview'); page.locator('nav button').first.focus();page.keyboard.press('Tab')
    assert page.evaluate('document.activeElement.tagName')=='BUTTON'
    assert not errors, errors
    passed('keyboard navigation and zero uncaught JavaScript errors; offline local file')
    # Representative interactive flows at a mobile viewport, not just rendering.
    page.set_viewport_size({'width':390,'height':844})
    nav('Implementation tracker');page.get_by_label('Workstream',exact=True).select_option('Registry operations');rows(40)
    download('Export filtered CSV','synthetic_workstreams_filtered.csv',40)
    nav('Recommendation traceability');page.get_by_label('Filter by phase').select_option('Phase 1');rows(2)
    nav('Decision exercises');page.locator('input[name=q0]').first.check();assert '1/35' in page.locator('#decisionScore').inner_text()
    page.get_by_role('button',name='Reset exercise').click()
    passed('mobile filtering, CSV download, accessible select labels and decision exercise')
    # Standalone copy contains no companion data or Markdown files.
    with tempfile.TemporaryDirectory() as td:
        f=Path(td)/'standalone.html';f.write_bytes((root/'index.html').read_bytes())
        page.goto(f.as_uri())
        for name in names: nav(name)
        nav('Briefing & sources');download('Methodology and data dictionary','methodology.md')
        passed('standalone HTML: every module loads offline and embedded methodology downloads')
    assert not errors,errors
    print(f'PASS: {len(checks)} regression groups',flush=True)
    b.close()
