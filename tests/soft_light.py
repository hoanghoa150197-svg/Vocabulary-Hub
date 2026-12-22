"""V0.13.1 theme controls and rendered colors, using mocked local storage."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import base64
root=Path(__file__).resolve().parents[1]
expected={'slate-soft':('#e2e7ed','#e8ecf1','#f0f2f5'), 'sand':('#e8e5df','#ede9e3','#f3f0ea'), 'latte':('#dce0e8','#e6e9ef','#eff1f5'), 'sage':('#dfe7df','#e6ece5','#eff3ed'), 'paper':('#e8e0cd','#eee8d8','#f5efe1'), 'mist':('#dae3eb','#e2eaf1','#ebf0f5'), 'classic':('#f5f6f8','#ffffff','#ffffff')}
def rgb(h):return 'rgb('+', '.join(str(int(h[i:i+2],16)) for i in [1,3,5])+')'
def lum(h):
 v=[int(h[i:i+2],16)/255 for i in [1,3,5]]
 return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip([.2126,.7152,.0722],v))
def contrast(a,b):return (max(lum(a),lum(b))+.05)/(min(lum(a),lum(b))+.05)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<html><head><meta name="viewport" content="width=device-width,initial-scale=1"></head><body><div id="app"></div></body></html>')
 page.add_style_tag(content=(root/'src/style.css').read_text())
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 for f in ['config.js','exchange.js','transfer.js','app.js']:page.add_script_tag(content=(root/'src'/f).read_text())
 def click(a,v=None):
  loc=page.locator(f'[data-action="{a}"]'+(f'[data-value="{v}"]' if v else ''))
  el=loc.filter(visible=True).first
  if not loc.filter(visible=True).count():el=loc.first;el.evaluate("e=>{if(e.closest('details'))e.closest('details').open=true;}")
  el.click()
 def bg(sel):return page.locator(sel).first.evaluate('(el)=>getComputedStyle(el).backgroundColor')
 def tokens():return page.evaluate("Object.fromEntries(['bg','surface','side','table-head','active','hover','text','muted','blue','accent','green','red'].map(k=>[k,getComputedStyle(document.documentElement).getPropertyValue('--'+k).trim()]))")
 def pref(k,v):page.locator(f'[data-ui-pref="{k}"]').select_option(v)
 def screenshot(name):
  page.locator('.logo, .top-logo').evaluate_all('(els,url)=>els.forEach(el=>el.src=url)','data:image/png;base64,'+base64.b64encode((root/'icons/icon-192.png').read_bytes()).decode())
  page.screenshot(path=str(root.parent/name))
 click('page','vocab');assert page.locator('html').get_attribute('data-light-scheme')=='slate-soft';assert bg('body')==rgb(expected['slate-soft'][0]);screenshot('Vocabulary-Hub-V0.13.1-Soft-Slate.png')
 initial=page.evaluate("localStorage.getItem('vh-local-v02')")
 page.locator('.appearance-menu summary').click()
 for scheme,cols in expected.items():
  pref('lightScheme',scheme);assert bg('body')==rgb(cols[0]);assert bg('.mainnav')==rgb(cols[1]);assert bg('.tablewrap')==rgb(cols[2]);assert page.locator('.theme-swatches').get_attribute('data-preview-scheme')==scheme
  for accent in ['auto','blue','teal','slate','purple']:
   pref('palette',accent);t=tokens()
   for fg in ['text','muted','blue','green','red']:
    for back in ['bg','surface','side','table-head','active','hover']:assert contrast(t[fg],t[back])>=4.5,(scheme,accent,fg,back,t)
   assert contrast('#ffffff',t['accent'])>=4.5
  pref('palette','auto')
 pref('lightScheme','sand');page.keyboard.press('Escape');screenshot('Vocabulary-Hub-V0.13.1-Warm-Sand.png')
 click('theme');dark=tokens();page.locator('.appearance-menu summary').click();pref('lightScheme','mist');assert tokens()==dark;page.keyboard.press('Escape');click('theme');assert bg('body')==rgb(expected['mist'][0]);assert page.evaluate("JSON.parse(localStorage.getItem('vh-local-v02:prefs')).lightScheme")=='mist'
 click('page','settings');pref('lightScheme','latte');assert bg('body')==rgb(expected['latte'][0]);click('page','vocab');click('new-item');assert bg('dialog')==rgb(expected['latte'][2]);page.keyboard.press('Escape');page.locator('dialog').wait_for(state='detached')
 page.set_viewport_size({'width':390,'height':844});page.locator('.appearance-menu summary').click();pref('lightScheme','sage');page.keyboard.press('Escape');assert bg('.mobile-bottom')==rgb(expected['sage'][1]);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');screenshot('Vocabulary-Hub-V0.13.1-Mobile.png')
 assert page.evaluate("localStorage.getItem('vh-local-v02')")==initial,'theme settings changed data'
 assert not errors,errors;b.close()
print('PASS: 7 themes × 5 accents, contrast >=4.5 for text/status/links on 6 surfaces, white CTA labels, desktop/mobile, settings, dialog, saved preferences, dark tokens unchanged, data unchanged')
