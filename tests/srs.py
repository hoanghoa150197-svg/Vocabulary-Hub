from pathlib import Path
from playwright.sync_api import sync_playwright
from datetime import date,timedelta
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<html><body><div id="app"></div></body></html>');page.add_style_tag(content=(root/'src/style.css').read_text());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})");page.add_script_tag(content=(root/'src/exchange.js').read_text());page.add_script_tag(content=(root/'src/app.js').read_text())
 def click(a,v=None):
  target=page.locator(f'[data-action="{a}"]'+(f'[data-value="{v}"]' if v else ''))
  visible=target.filter(visible=True)
  if visible.count():visible.first.click();return
  el=target.first
  el.evaluate("b=>{const d=b.closest('details');if(d)d.open=true;}")
  el.click()
 def db():return page.evaluate("JSON.parse(localStorage.getItem('vh-local-v02'))")
 def select(id):page.locator(f'[data-action=select][data-value="{id}"]').check()
 def save():page.locator('dialog button[type=submit]').click();page.locator('dialog').wait_for(state='detached',timeout=3000)
 def start(id,day,steps=None):select(id);click('srs-start');page.locator('[name=startDate]').fill(day.isoformat());
 # actual local date, not machine timezone
 now=date.fromisoformat(page.evaluate("new Intl.DateTimeFormat('sv-SE',{timeZone:'Asia/Ho_Chi_Minh',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date())"))
 d=db();assert d['version']==4 and not d['srsCycles'];assert d['items'][0]['legacySchedule'];assert page.evaluate("localStorage.getItem('vh-v04-before-v05')!==null")
 click('page','vocab');click('topic','today');assert page.locator('tbody tr').count()==0;click('topic','all')
 start('vocab-en-0',now-timedelta(days=31));save();d=db();assert len(d['srsReviews'])==6;assert [r['dueDate'] for r in d['srsReviews']]==[(now-timedelta(days=31)+timedelta(days=n)).isoformat() for n in [1,3,5,7,12,30]]
 start('vocab-en-1',now);save();start('vocab-en-2',now-timedelta(days=1));save();click('topic','tomorrow');assert page.locator('tbody tr').count()==1;click('topic','today');assert page.locator('tbody tr').count()==2
 select('vocab-en-0');click('srs-forget');save();d=db();assert len(d['reviewHistory'])==1 and d['srsReviews'][0]['status']=='pending';assert page.locator('tbody tr').count()==2
 for i in range(6):
  select('vocab-en-0');click('srs-remember');save();assert sum(r['status']=='completed' for r in db()['srsReviews'][:6])==i+1
 assert db()['srsCycles'][0]['status']=='completed';assert page.locator('tbody tr').count()==1
 click('topic','all');start('vocab-en-0',now);save();assert len([c for c in db()['srsCycles'] if c['itemId']=='vocab-en-0'])==2
 select('vocab-en-0');click('srs-start');assert page.locator('dialog').count()==0;page.locator('[data-action=select][data-value=vocab-en-0]').uncheck()
 click('topic','today');page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.6-desktop.png'));click('page','calendar');assert page.locator('.cal-cell').count()>=28;assert '7' in page.locator('.metrics').inner_text();page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.6-calendar.png'))
 click('page','settings');click('srs-settings');page.locator('[name=intervals]').fill('1, 2, 4, 8, 16, 32');save();assert db()['srsSettings']['intervals']==[1,2,4,8,16,32];assert db()['srsCycles'][1]['intervals']==[1,3,5,7,12,30]
 click('page','vocab');click('detail','vocab-en-0');click('srs-cancel','vocab-en-0');save();assert db()['srsCycles'][-1]['status']=='cancelled';assert len(db()['reviewHistory'])==7
 click('lang','zh');click('topic','today');assert page.locator('tbody tr').count()==0
 page.set_viewport_size({'width':390,'height':844});click('page','calendar') if page.locator('[data-action=page][data-value=calendar]').first.is_visible() else (click('nav'),click('page','calendar'));assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.6-mobile.png'));assert not errors,errors
 b.close()
print('PASS: migration, opt-in, 6 dates, overdue, tomorrow, forget, complete, restart, active protection, calendar, custom defaults, cancellation, EN/CN separation, mobile')
