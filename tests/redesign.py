from pathlib import Path
from playwright.sync_api import sync_playwright
from datetime import date,timedelta
import base64
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':900})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content('<html lang="vi"><head><meta name="viewport" content="width=device-width,initial-scale=1"></head><body><div id="app"></div></body></html>')
    page.add_style_tag(content=(root/'src/style.css').read_text())
    page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
    for f in ['config.js','exchange.js','app.js']:page.add_script_tag(content=(root/'src'/f).read_text())
    def click(a,v=None):
        loc=page.locator(f'[data-action="{a}"]'+(f'[data-value="{v}"]' if v else ''))
        if loc.filter(visible=True).count():loc.filter(visible=True).first.click();return
        el=loc.first;el.evaluate("b=>{const d=b.closest('details');if(d)d.open=true;}");el.click()
    def save():page.locator('dialog button[type=submit]').click();page.locator('dialog').wait_for(state='detached')
    def db():return page.evaluate("JSON.parse(localStorage.getItem('vh-local-v02'))")
    def logo():
        page.locator('.logo, .top-logo').evaluate_all('(els,url)=>els.forEach(el=>el.src=url)','data:image/png;base64,'+base64.b64encode((root/'icons/icon-192.png').read_bytes()).decode())
    click('page','vocab');assert page.locator('.selection-tools').is_hidden()
    logo();page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.12-desktop.png'))
    page.locator('[data-action=select-all]').check();assert page.locator('.selection-tools').is_visible();click('srs-start');save();assert len(db()['srsCycles'])>0
    page.locator('[data-action=select-all]').check();page.locator('.selection-actions details').filter(has_text='SRS').locator('summary').click();logo();page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.12-srs-menu.png'))
    click('srs-cancel');save();assert all(x['status']=='cancelled' for x in db()['srsCycles'])
    if page.locator('.selection-tools').is_visible():click('clear-selection')
    assert page.locator('.selection-tools').is_hidden()
    page.locator('.appearance-menu summary').click();page.locator('[data-ui-pref=palette]').select_option('teal');assert page.locator('html').get_attribute('data-palette')=='teal';page.locator('[data-ui-pref=font]').select_option('large');page.locator('[data-ui-pref=density]').select_option('standard');page.locator('[data-ui-pref=longText]').select_option('full');assert page.locator('.tablewrap').get_attribute('class').endswith('standard')
    assert page.evaluate("JSON.parse(localStorage.getItem('vh-local-v02:prefs')).palette")=='teal'
    page.keyboard.press('Escape');click('theme');logo();page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.12-dark.png'));click('theme')
    page.set_viewport_size({'width':390,'height':844});assert page.locator('.mobile-bottom').is_visible();assert page.locator('tbody td[data-field=word]').first.is_visible();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.wait_for_timeout(1800);logo();page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.12-mobile.png'))
    page.locator('.appearance-menu summary').click();page.locator('[data-ui-pref=mobileView]').select_option('table');assert page.locator('html').get_attribute('data-mobile-view')=='table';page.keyboard.press('Escape');assert page.locator('tbody td:nth-child(2)').first.is_visible();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    browser.close()
print('PASS: contextual toolbar, menu SRS bulk cancel, theme/palette/font/density preferences, mobile list/full table, no page errors')
