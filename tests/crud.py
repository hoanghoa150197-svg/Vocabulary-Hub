from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"></head><body><div id="app"></div></body></html>')
 page.add_style_tag(content=(root/'src/style.css').read_text())
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})")
 def load():
  page.add_script_tag(content=(root/'src/config.js').read_text());page.add_script_tag(content=(root/'src/exchange.js').read_text());page.add_script_tag(content=(root/'src/app.js').read_text())
 load()
 def click(a,v=None):
  target=page.locator(f'[data-action="{a}"]'+(f'[data-value="{v}"]' if v else ''))
  visible=target.filter(visible=True)
  if visible.count():visible.first.click();return
  el=target.first
  el.evaluate("b=>{const d=b.closest('details');if(d)d.open=true;}")
  el.click()
 def save(): page.locator('dialog button[type=submit]').click();page.locator('dialog').wait_for(state='detached',timeout=3000)
 click('page','vocab');click('new-topic');page.locator('dialog [name=name]').fill('Test parent');save()
 click('new-topic');page.locator('dialog [name=name]').fill('Test child');page.locator('dialog [name=parent]').select_option(label='Test parent');save()
 page.get_by_role('button',name='Test child',exact=True).click();click('new-item');page.locator('dialog [name=word]').fill('test word');page.locator('dialog [name=meaning]').fill('test meaning');save();assert page.locator('tbody tr').count()==1
 page.locator('td[data-field=meaning]').dblclick();page.locator('.inline-editor').fill('edited meaning');page.locator('.inline-editor').press('Enter');assert 'edited meaning' in page.locator('tbody').inner_text()
 click('new-lesson');page.locator('dialog [name=name]').fill('Test lesson');save();page.locator('[data-action=select-all]').check();click('attach');page.locator('dialog [name=target]').select_option(label='Test lesson');save();page.get_by_role('button',name='Test lesson',exact=True).click();assert page.locator('tbody tr').count()==1
 page.locator('[data-action=select-all]').check();click('delete-items');assert 'chỉ bị loại' in page.locator('dialog').inner_text();save();assert page.locator('tbody tr').count()==0;assert page.locator('[data-action=trash]').count()==0
 click('topic','all');assert 'test word' in page.locator('tbody').inner_text();page.get_by_role('button',name='Test child',exact=True).click();page.locator('[data-action=select-all]').check();click('attach');page.locator('dialog [name=target]').select_option(label='Test lesson');save();page.get_by_role('button',name='Test lesson',exact=True).click()
 page.evaluate("document.getElementById('app').outerHTML='<div id=app></div>'");load();click('page','vocab');page.get_by_role('button',name='Test lesson',exact=True).click();assert 'edited meaning' in page.locator('tbody').inner_text()
 click('new-item');page.locator('dialog [name=word]').fill('owned by lesson');save();page.get_by_role('button',name='owned by lesson',exact=True).locator('xpath=ancestor::tr').locator('input[type=checkbox]').check();click('delete-items');assert 'Xóa vĩnh viễn' in page.locator('dialog button[type=submit]').inner_text();save();click('topic','all');assert 'owned by lesson' not in page.locator('tbody').inner_text();assert 'test word' in page.locator('tbody').inner_text()
 page.get_by_role('button',name='Test child',exact=True).click();page.locator('[data-action=select-all]').check();click('delete-items');save();click('topic','all');assert 'test word' not in page.locator('tbody').inner_text();page.get_by_role('button',name='Test lesson',exact=True).click();assert page.locator('tbody tr').count()==0
 # Actual folder deletion: child content is purged and its other memberships disappear.
 page.on('dialog',lambda d:d.accept() if d.type=='confirm' else d.dismiss())
 def state():return page.evaluate("JSON.parse(localStorage.getItem('vh-local-v02'))")
 def named(kind,name):return next(x['id'] for x in state()[kind] if x['name']==name)
 child=named('topics','Test child');parent=named('topics','Test parent');lesson=named('lessons','Test lesson')
 click('topic',child);click('new-item');page.locator('dialog [name=word]').fill('folder owned');save();page.locator('[data-action=select-all]').check();click('attach');page.locator('dialog [name=target]').select_option(lesson);save();click('edit-topic',parent);page.locator('dialog [data-remove]').click();page.locator('dialog').wait_for(state='detached');assert not any(t['id'] in [parent,child] for t in state()['topics']);assert not any(x['word']=='folder owned' for x in state()['items']);assert next(l for l in state()['lessons'] if l['id']==lesson)['items']==[]
 # Lesson folder removes directly created content but preserves referenced existing data.
 click('topic','all');click('new-item');page.locator('dialog [name=word]').fill('standalone retained');save();page.get_by_role('button',name='standalone retained',exact=True).locator('xpath=ancestor::tr').locator('input[type=checkbox]').check();click('attach');page.locator('dialog [name=target]').select_option(lesson);save();click('lesson',lesson);click('new-item');page.locator('dialog [name=word]').fill('folder lesson owned');save();click('edit-lesson',lesson);page.locator('dialog [data-remove]').click();page.locator('dialog').wait_for(state='detached');assert not any(l['id']==lesson for l in state()['lessons']);assert not any(x['word']=='folder lesson owned' for x in state()['items']);assert any(x['word']=='standalone retained' for x in state()['items'])
 click('columns');click('all-cols');assert page.locator('thead th').count()==20;click('lang','zh');click('all-cols');assert page.locator('thead th').count()==21
 click('page','sentence');click('page','shadow');click('shadow-tab','words');click('page','memory');click('lang','general');assert page.locator('tbody tr').count()>0
 click('theme');click('theme');click('page','vocab');page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.6-desktop.png'));page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.6-mobile.png'));assert not errors,errors
 b.close()
print('PASS: local persistence/reload, topic hierarchy, CRUD, inline edit, lesson membership, ownership deletion, recursive topic and lesson folder deletion, no trash, detach, schema, navigation, theme, mobile, no page errors')
