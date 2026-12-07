import base64, hashlib, json, os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

html=Path('lizhai_expert_review_batch2_10.html').resolve()
work=Path('work/batch2')
checkpoint=json.loads((work/'verified_checkpoint.json').read_text())
cases=json.loads((work/'verified_data.json').read_text())
by_path={i['path']:i for i in checkpoint['verified_images']}
assert len(cases)==10 and len(by_path)==10
assert [c['id'] for c in cases]==checkpoint['batch']
assert len({c['book'] for c in cases})==5
assert sum(len(c['scans'])>1 for c in cases)==2
network=[]; errors=[]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('XUEJI_CHROMIUM'),args=['--no-sandbox'])
    def session(width=1280,height=920):
        ctx=browser.new_context(offline=True,accept_downloads=True,viewport={'width':width,'height':height})
        ctx.on('request',lambda req: network.append(req.url) if req.url.startswith(('http:','https:','ws:','wss:')) else None)
        page=ctx.new_page()
        page.on('pageerror',lambda err: errors.append(str(err)))
        page.on('console',lambda msg: errors.append(msg.text) if msg.type=='error' else None)
        response=page.goto(html.as_uri(),wait_until='domcontentloaded')
        assert response.ok
        return ctx,page
    ctx,page=session()
    expect(page.locator('article')).to_have_count(10)
    expect(page.locator('figure')).to_have_count(12)
    assert page.locator('[role=tab], [role=tablist]').count()==0
    for i,c in enumerate(cases,1):
        a=page.locator(f'#case{i}')
        assert a.get_attribute('data-id')==c['id']
        assert a.locator('.original').text_content()==c['body']
        assert a.locator('.translation').text_content()==c['translation']
        assert a.locator('.scanpane').bounding_box()['y'] < a.locator('.original').bounding_box()['y'] < a.locator('.translation').bounding_box()['y']
        assert a.locator('figure').count()==len(c['scans'])
        for j,s in enumerate(c['scans']):
            fig=a.locator('figure').nth(j)
            assert [fig.get_attribute(f'data-{k}') for k in ('path','order','page')]==[s['path'],str(j+1),str(s['page'])]
            trigger=fig.locator('button')
            trigger.scroll_into_view_if_needed()
            img=fig.locator('img')
            expect(img).to_have_js_property('naturalWidth',s['width'])
            expect(img).to_have_js_property('naturalHeight',s['height'])
            uri=img.get_attribute('src')
            assert uri.startswith('data:image/jpeg;base64,')
            assert hashlib.sha256(base64.b64decode(uri.split(',',1)[1],validate=True)).hexdigest()==by_path[s['path']]['sha256']
            trigger.click()
            expect(page.locator('#zoom-dialog')).to_be_visible()
            expect(page.locator('#zoom-img')).to_have_js_property('naturalWidth',s['width'])
            assert page.locator('#zoom-img').get_attribute('src') == uri
            width=page.locator('#zoom-img').bounding_box()['width']
            page.locator('#zoom-plus').click()
            assert page.locator('#zoom-img').bounding_box()['width']>width
            page.locator('#zoom-original').click()
            assert abs(page.locator('#zoom-img').bounding_box()['width']-s['width'])<1
            page.keyboard.press('Escape')
            expect(page.locator('#zoom-dialog')).to_be_hidden()
    assert [(c['id'],[s['page'] for s in c['scans']]) for c in cases if len(c['scans'])>1]==[('XJ-BYCY-C-V5-L0026',[5,6]),('XJ-KCLY-C-H1-P010-1',[5,6])]
    page.locator('#case1 input[value=pass]').check()
    page.locator('#case2 input[value=fail]').check()
    expect(page.locator('#note2')).to_have_js_property('required',True)
    page.locator('#note2').fill('  ')
    page.locator('#export').click()
    expect(page.locator('#message')).to_contain_text('请先填写')
    expect(page.locator('#note2')).to_be_focused()
    expect(page.locator('#progress')).to_have_text('已审核 1 / 10 案')
    page.reload(wait_until='domcontentloaded')
    expect(page.locator('#case2 input[value=fail]')).to_be_checked()
    expect(page.locator('#note2')).to_have_value('  ')
    note='测试：核对方名与页序。\n此为内部验收。'
    page.locator('#note1').fill('通过案选填意见')
    page.locator('#note2').fill(note)
    with page.expect_download() as d:
        page.locator('#export').click()
    file=work/'partial_test.json';d.value.save_as(file)
    obj=json.loads(file.read_text())
    assert not obj['complete']
    assert [r['case_id'] for r in obj['records']]==checkpoint['batch']
    assert [(r['decision'],r['comment']) for r in obj['records']][:3]==[('pass','通过案选填意见'),('fail',note),('unreviewed','')]
    bctx,b=session(390,844)
    expect(b.locator('#progress')).to_have_text('已审核 0 / 10 案')
    with b.expect_file_chooser() as fc:
        b.locator('#import').click()
    fc.value.set_files(file)
    expect(b.locator('#message')).to_contain_text('导入成功')
    expect(b.locator('#note1')).to_have_value('通过案选填意见')
    expect(b.locator('#note2')).to_have_value(note)
    expect(b.locator('#case1 input[value=pass]')).to_be_checked()
    expect(b.locator('#case2 input[value=fail]')).to_be_checked()
    assert b.evaluate('document.documentElement.scrollWidth === innerWidth')
    assert d.value.suggested_filename.startswith('薛己医案_第二批10案')
    b.locator('#file-import').set_input_files(work.parent/'partial_test.json')
    expect(b.locator('#message')).to_contain_text('导入失败')
    expect(b.locator('#note2')).to_have_value(note)
    for i in range(3,11):
        page.locator(f'#case{i} input[value=pass]').check()
    with page.expect_download() as d:
        page.locator('#export').click()
    full=work/'full_test.json';d.value.save_as(full)
    assert json.loads(full.read_text())['complete']
    b.once('dialog',lambda dlg: dlg.accept())
    b.locator('#file-import').set_input_files(full)
    expect(b.locator('#progress')).to_have_text('已审核 10 / 10 案')
    expect(b.locator('#note2')).to_have_value(note)
    b.reload(wait_until='domcontentloaded')
    expect(b.locator('#progress')).to_have_text('已审核 10 / 10 案')
    expect(b.locator('#note2')).to_have_value(note)
    first_path=html.with_name('lizhai_expert_review_10.html')
    b.goto(first_path.as_uri(),wait_until='domcontentloaded')
    expect(b.locator('#progress')).to_have_text('已审核 0 / 10 案')
    b.locator('#file-import').set_input_files(full)
    expect(b.locator('#message')).to_contain_text('导入失败')
    assert not network and not errors,(network,errors)
    release={'chromium':browser.version,'url_scheme':'file:','offline':True,'network_requests':len(network),'browser_errors':len(errors),'cases':10,'page_references_verified':12,'unique_images':10,'cross_page_cases':2,'fail_note_required_export_blocked':True,'automatic_save_reload':True,'partial_and_full_download_reimport':True,'cross_import_rejected_both_ways':True,'narrow_viewport_no_horizontal_overflow':True}
    (work/'browser_acceptance.json').write_text(json.dumps(release,indent=2)+'\n')
    print(json.dumps(release))
