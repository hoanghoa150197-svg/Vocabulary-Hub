from pathlib import Path
from playwright.sync_api import sync_playwright
from datetime import date,timedelta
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
 def select(id):page.locator(f'[data-action=select][data-value="{id}"]').check()
 def filt(k,v):page.locator(f'[data-learning-filter="learning{k}"]').select_option(v)
 def count():return page.locator('tbody tr').count()
 def save():page.locator('dialog button[type=submit]').click();page.locator('dialog').wait_for(state='detached')
 load();click('page','vocab');assert count()==7
 assert page.locator('[data-field=learningMemory]').all_inner_texts()==['Chưa đánh giá']*7
 select('vocab-en-0');select('vocab-en-1');click('memory-mark','known');assert [x.get('memoryStatus') for x in db()['items'][:2]]==['known','known'];assert not db()['srsCycles']
 select('vocab-en-2');click('memory-mark','unknown');filt('Memory','known');assert count()==2
 filt('Progress','none');assert count()==2
 select('vocab-en-0');click('srs-start');page.locator('[name=startDate]').fill((date.today()-timedelta(days=31)).isoformat());save();assert count()==1
 filt('Progress','active');assert count()==1
 before=db();select('vocab-en-0');click('memory-mark','unknown');assert count()==0;after=db();assert all(after[k]==before[k] for k in ['srsCycles','srsReviews','reviewHistory'])
 click('learning-clear');assert count()==7
 page.locator('.learning-quick summary').click();click('learning-quick','memory:unknown');assert count()==2
 click('learning-clear');select('vocab-en-0');click('memory-mark','unrated');assert 'memoryStatus' not in db()['items'][0]
 # Scope: topic and lesson references share status
 topic=next(x['id'] for x in db()['topics'] if x['name']=='Daily Routines' and x['key']=='vocab|en');click('topic',topic);filt('Memory','known');assert count()==1
 click('learning-clear');click('new-lesson');page.locator('dialog [name=name]').fill('Learning test');save();lid=next(x['id'] for x in db()['lessons'] if x['name']=='Learning test');select('vocab-en-1');click('attach');page.locator('dialog select').select_option(lid);save();click('lesson',lid);filt('Memory','known');assert count()==1
 # Full backup vs content-only privacy and import
 assert page.evaluate("""()=>{let d=JSON.parse(localStorage.getItem('vh-local-v02'));let b=VHTransfer.packageLessons(d,[],true,true),c=VHTransfer.packageLessons(d,[],false,true);let m=VHTransfer.merge(VHTransfer.blank(),b,()=>"test-"+Math.random().toString(36).slice(2),true).data;return b.data.items.some(x=>x.memoryStatus==='known')&&!c.data.items.some(x=>'memoryStatus' in x)&&m.items.some(x=>x.memoryStatus==='known')}""")
 click('topic','all');click('columns');page.locator('[data-action=col][data-value=learningMemory]').uncheck();assert not page.locator('[data-field=learningMemory]').count();page.locator('[data-action=col][data-value=learningMemory]').check();assert count()==7
 page.evaluate("document.getElementById('app').outerHTML='<div id=app></div>'");load();click('page','vocab');filt('Memory','known');assert count()==1
 click('lang','zh');assert count()==4;select('vocab-zh-0');click('memory-mark','known');filt('Memory','known');assert count()==1
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert page.locator('[data-field=learningMemory]').first.is_visible();assert not errors,errors
 b.close()
print('PASS: EN/CN status, combined filters, scope, references, SRS independence, private backup, hide columns, reload, mobile')
