from pathlib import Path
from playwright.sync_api import sync_playwright
import base64
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900});page.set_default_timeout(5000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<html><head><meta name="viewport" content="width=device-width,initial-scale=1"></head><body><div id="app"></div></body></html>');page.add_style_tag(content=(root/'src/style.css').read_text());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 def load():
  for f in ['config.js','exchange.js','transfer.js','app.js']:page.add_script_tag(content=(root/'src'/f).read_text())
 def click(a,v=None):
  target=page.locator(f'[data-action="{a}"]'+(f'[data-value="{v}"]' if v else ''));el=target.filter(visible=True).first
  if not target.filter(visible=True).count():el=target.first;el.evaluate("e=>{if(e.closest('details'))e.closest('details').open=true;}")
  el.click()
 def db():return page.evaluate("JSON.parse(localStorage.getItem('vh-local-v02'))")
 def save():page.locator('dialog button[type=submit]').click();page.locator('dialog').wait_for(state='detached')
 def named(kind,name):return next(x['id'] for x in db()[kind] if x['name']==name)
 def newtopic(name,parent=None):
  click('new-topic');page.locator('dialog [name=name]').fill(name)
  if parent:page.locator('dialog [name=parent]').select_option(parent)
  save();return named('topics',name)
 def imp(text,policy='allow'):
  click('import-data');page.locator('#im-text').fill(text);page.locator('#im-map').click();page.locator('#im-policy').select_option(policy);page.locator('#im-check').click()
 def commit():page.locator('#im-commit').click();page.locator('dialog').wait_for(state='detached')
 def shot(name):
  page.locator('.logo,.top-logo').evaluate_all('(els,url)=>els.forEach(e=>e.src=url)','data:image/png;base64,'+base64.b64encode((root/'icons/icon-192.png').read_bytes()).decode());page.screenshot(path=str(root.parent/name))
 load();click('page','vocab');parent=newtopic('Học theo sách');weather=newtopic('Weather',parent);feelings=newtopic('Feelings',parent)
 before=db();click('folders-close');assert not page.locator(f'[data-action=topic][data-value="{weather}"]').count();page.locator('#folder-query').fill('weather');assert page.locator(f'[data-action=topic][data-value="{weather}"]').count()==1;assert page.locator(f'[data-action=topic][data-value="{parent}"]').count()==1;assert not page.locator(f'[data-action=topic][data-value="{feelings}"]').count();page.locator('#folder-query').fill('hoc theo sach');assert page.locator(f'[data-action=topic][data-value="{feelings}"]').count();page.locator('#folder-query').fill('');assert not page.locator(f'[data-action=topic][data-value="{weather}"]').count();assert db()==before
 page.evaluate("document.getElementById('app').outerHTML='<div id=app></div>'");load();click('page','vocab');assert not page.locator(f'[data-action=topic][data-value="{weather}"]').count();click('folder-toggle',parent);click('topic',weather)
 imp('Từ tiếng Anh\tNghĩa\nwake up\tThức dậy (v)\nHOT\tNóng\nhot\tNóng');assert '3 mới' in page.locator('#im-preview').inner_text();assert '2 mục trùng' in page.locator('#im-preview').inner_text();commit();assert len(db()['items'])==len(before['items'])+3;assert db()['srsCycles']==before['srsCycles'];assert len(set(x['id'] for x in db()['items']))==len(db()['items']);assert page.locator('.duplicate-word').count()==3;assert page.locator('td:not([data-field=word]) .duplicate-word').count()==0
 click('topic','all');assert page.locator('.duplicate-word').count()==4
 page.locator('.appearance-menu summary').click();page.locator('[data-ui-pref=markDuplicates]').select_option('off');assert not page.locator('.duplicate-word').count();page.locator('[data-ui-pref=markDuplicates]').select_option('on');page.keyboard.press('Escape');assert page.locator('.duplicate-word').count()==4
 click('new-lesson');page.locator('dialog [name=name]').fill('Bài kiểm tra');save();lesson=named('lessons','Bài kiểm tra');page.locator('#folder-query').fill('bai kiem tra');assert page.locator(f'[data-action=lesson][data-value="{lesson}"]').count()==1;page.locator('#folder-query').fill('');click('lesson',lesson);imp('Từ tiếng Anh\tNghĩa\nhot\tNóng');commit();assert len(next(l for l in db()['lessons'] if l['id']==lesson)['items'])==1;assert page.locator('.duplicate-word').count()==1
 click('topic','all');shot('Vocabulary-Hub-V0.14-desktop.png');click('lang','zh');imp('Chữ Hán\tNghĩa\n工作\tCông việc\n工作\tLàm việc');commit();assert page.locator('.duplicate-word').count()==3
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');click('mobile-topic-nav');page.locator('#folder-query').fill('不存在');assert 'Không tìm thấy chủ đề' in page.locator('#folder-results').inner_text();page.locator('#folder-query').fill('');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');shot('Vocabulary-Hub-V0.14-mobile.png');assert not errors,errors
 b.close()
print('PASS: folder collapse/reload, ancestor search, accent-insensitive lesson search, duplicate import EN/CN and lesson, independent IDs, underline across topics, toggle, mobile, unchanged SRS')
