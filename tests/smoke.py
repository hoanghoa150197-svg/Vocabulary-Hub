from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':900})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content('<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"></head><body><div id="app"></div></body></html>')
    page.add_style_tag(content=(root/'src/style.css').read_text())
    page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})")
    page.add_script_tag(content=(root/'src/config.js').read_text())
    page.add_script_tag(content=(root/'src/exchange.js').read_text());page.add_script_tag(content=(root/'src/app.js').read_text())
    assert page.locator('h1').inner_text()=='Tổng quan'
    page.locator('[data-action=page][data-value=vocab]').first.click()
    page.locator('[data-action=columns]').click();page.locator('[data-action=all-cols]').click()
    assert page.locator('thead th').count()==18 # 17 + select
    page.locator('[data-action=lang][data-value=zh]').click()
    page.locator('[data-action=all-cols]').click()
    assert page.locator('thead th').count()==19
    page.locator('#query').fill('工作');assert page.locator('tbody tr').count()==1
    page.locator('#query').fill('');page.locator('[data-action=topic][data-value=today]').click();assert page.locator('tbody tr').count()==0;page.locator('[data-action=topic][data-value=all]').click()
    page.locator('[data-action=select-all]').check();assert '4 đã chọn' in page.locator('#count').inner_text()
    page.locator('[data-action=detail]').first.click();assert page.locator('.drawer').count()==1;page.keyboard.press('Escape')
    for repo in ['sentence','shadow','memory']:
        page.locator(f'[data-action=page][data-value={repo}]').first.click()
        assert page.locator('tbody tr').count()>0
        if repo=='shadow':page.locator('[data-action=shadow-tab][data-value=words]').click();assert page.locator('tbody tr').count()>0
        if repo=='memory':page.locator('[data-action=lang][data-value=general]').click();assert page.locator('thead th').count()==5
    page.locator('[data-action=theme]').click();assert page.locator('html').get_attribute('data-theme')=='dark'
    page.locator('[data-action=theme]').click()
    page.locator('[data-action=page][data-value=search]').click();page.locator('#global-query').fill('work');assert page.locator('[data-action=result]').count()>0
    page.locator('[data-action=result]').first.click();assert page.locator('.drawer').count()==1;page.keyboard.press('Escape')
    page.locator('[data-action=page][data-value=vocab]').first.click();page.locator('[data-action=topic][data-value=today]').click()
    page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.6-smoke-desktop.png'))
    page.set_viewport_size({'width':390,'height':844});page.locator('[data-action=nav]').click();assert page.locator('.mainnav').is_visible();page.locator('[data-action=page][data-value=memory]').first.click();assert page.locator('h1').inner_text()=='Tất cả nội dung'
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.6-smoke-mobile.png'))
    assert not errors,errors
    browser.close()
print('PASS: navigation, EN/CN full columns, search, today, selection, drawer, all repos, dark mode, global search, mobile viewport; no page errors.')
