from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept() if d.type=='confirm' and 'mục cùng từ/câu' in d.message else d.dismiss())
 page.set_content('<html><body><div id="app"></div></body></html>');page.add_style_tag(content=(root/'src/style.css').read_text());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})");page.add_script_tag(content=(root/'src/exchange.js').read_text());page.add_script_tag(content=(root/'src/app.js').read_text())
 def click(a,v=None):
  target=page.locator(f'[data-action="{a}"]'+(f'[data-value="{v}"]' if v else ''))
  visible=target.filter(visible=True)
  if visible.count():visible.first.click();return
  el=target.first
  el.evaluate("b=>{const d=b.closest('details');if(d)d.open=true;}")
  el.click()
 def fill(k,v):page.locator(f'dialog [name={k}]').fill(v)
 def save():page.locator('dialog button[type=submit]').click();page.locator('dialog').wait_for(state='detached',timeout=3000)
 def db():return page.evaluate("JSON.parse(localStorage.getItem('vh-local-v02'))")
 click('page','sentence');click('lang','zh');click('new-lesson');fill('name','Bài khóa thử');page.locator('[name=lessonType]').select_option('passage');save();page.get_by_role('button',name='Bài khóa thử',exact=True).click();click('new-item');fill('word','我学习汉语。');fill('meaning','Tôi học tiếng Trung.');fill('custom','我/学习/汉语/。');page.locator('[name=sentenceType]').select_option('sentence');save();assert any(x.get('custom')=='我/学习/汉语/。' for x in db()['items']);assert any(x.get('lessonType')=='passage' for x in db()['lessons'])
 click('page','shadow');click('new-lesson');fill('name','SRT test');fill('videoUrl','https://example.com/video');save();page.get_by_role('button',name='SRT test',exact=True).click();click('import-srt');fill('srt','1\n00:00:01,000 --> 00:00:02,000\nHello.\n\n2\n00:00:02,000 --> 00:00:03,000\nHello.');page.locator('#srt-preview').click();assert '2 câu' in page.locator('#srt-result').inner_text();save();d=db();l=next(x for x in d['lessons'] if x['name']=='SRT test');assert len(set(l['items']))==2;assert [x['startMs'] for x in d['items'] if x['id'] in l['items']]==[1000,2000];assert l['videoUrl']=='https://example.com/video';click('import-srt');fill('srt','bad');page.locator('#srt-preview').click();assert 'thiếu thời gian' in page.locator('#srt-result').inner_text();page.locator('dialog [data-close]').first.click();page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.6-shadowing.png'))
 click('shadow-tab','words');click('new-item');fill('word','hello');fill('meaning','Xin chào');page.locator('[name=contextSentenceId]').select_option(l['items'][0]);save();assert any(x.get('contextSentenceId')==l['items'][0] for x in db()['items']);click('page','memory');click('lang','general');click('new-item');fill('word','Test concept');fill('meaning','Explanation');fill('extra','Note');save();assert any(x['word']=='Test concept' and x['key']=='memory|general' for x in db()['items']);assert not errors,errors
 b.close()
print('PASS: sentence metadata, ordered SRT append with repeated text, invalid SRT, video metadata, context link, general memory, no page errors')
