from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e))); page.on('dialog',lambda d:d.dismiss())
 page.set_content('<html><body><div id="app"></div></body></html>');page.add_style_tag(content=(root/'src/style.css').read_text());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 for f in ['config.js','exchange.js','app.js']:page.add_script_tag(content=(root/'src'/f).read_text())
 def click(a,v=None):
  target=page.locator(f'[data-action="{a}"]'+(f'[data-value="{v}"]' if v else ''))
  visible=target.filter(visible=True)
  if visible.count():visible.first.click();return
  el=target.first
  el.evaluate("b=>{const d=b.closest('details');if(d)d.open=true;}")
  el.click()
 def db():return page.evaluate("JSON.parse(localStorage.getItem('vh-local-v02'))")
 click('page','sentence');source=next(l for l in db()['lessons'] if l['key']=='sentence|en');click('lesson',source['id']);click('lesson-tools');page.locator('#lt-name').fill('Copy test');page.locator('#lt-save').click();page.locator('dialog').wait_for(state='detached');copy=next(l for l in db()['lessons'] if l['name']=='Copy test');assert copy['items']==source['items'] and copy['id']!=source['id']
 click('lesson-tools');page.locator('#lt-mode').select_option('merge');page.locator('#lt-other').select_option(copy['id']);page.locator('#lt-name').fill('Merge test');page.locator('#lt-save').click();page.locator('dialog').wait_for(state='detached');assert next(l for l in db()['lessons'] if l['name']=='Merge test')['items']==source['items']
 page.locator('tbody input[type=checkbox]').first.check();click('lesson-tools');page.locator('#lt-mode').select_option('split');page.locator('#lt-name').fill('Part one');page.locator('#lt-second').fill('Part two');page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.10-lessons.png'));page.locator('#lt-save').click();page.locator('dialog').wait_for(state='detached');assert next(l for l in db()['lessons'] if l['name']=='Part one')['items']==source['items'][:1];assert next(l for l in db()['lessons'] if l['name']=='Part two')['items']==source['items'][1:];assert next(l for l in db()['lessons'] if l['id']==source['id'])['items']==source['items']
 click('page','vocab');page.locator('tbody input[type=checkbox]').nth(1).check();before=db();click('cross-copy');page.locator('#cc-dest').select_option('memory');page.locator('#cc-save').click();page.locator('dialog').wait_for(state='detached');after=db();assert len(after['items'])==len(before['items'])+1;assert after['items'][-1]['key']=='memory|en';assert after['items'][-1]['id'] not in [x['id'] for x in before['items']];assert after['srsCycles']==before['srsCycles'];assert after['lessons']==before['lessons'];assert after['items'][:-1]==before['items']
 # Reject blank and duplicate inline values, preserve original.
 cell=page.locator('td[data-field=word]').first;cell.dblclick();page.locator('.inline-editor').fill('   ');page.locator('.inline-editor').press('Enter');assert db()['items']==after['items'];cell.dblclick();page.locator('.inline-editor').fill('get dressed');page.locator('.inline-editor').press('Enter');assert db()['items']==after['items'];assert not errors,errors
 # Verify successful table undo and refusal once another change exists.
 def import_word(word):
  click('page','vocab');click('import-data');page.locator('#im-text').fill('Từ tiếng Anh\tNghĩa\n'+word+'\tNghĩa thử');page.locator('#im-map').click();page.locator('#im-check').click();page.locator('#im-commit').click();page.locator('dialog').wait_for(state='detached')
 prior=db();import_word('undo demo');assert len(db()['items'])==len(prior['items'])+1
 # Override confirmation just for this test; earlier duplicate was dismissed.
 page.evaluate('window.confirm=()=>true');click('page','settings');click('table-undo');assert db()==prior
 import_word('undo changed');click('new-item');page.locator('dialog [name=word]').fill('later edit');page.locator('dialog button[type=submit]').click();page.locator('dialog').wait_for(state='detached');latest=db();click('page','settings');click('table-undo');assert db()==latest
 assert not errors,errors
 b.close()

print('PASS: copy/merge/split lessons, preserve original IDs and order, cross-repo copy, SRS protection, inline empty/duplicate validation, safe table undo')
