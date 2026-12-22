from pathlib import Path
from playwright.sync_api import sync_playwright
import json,base64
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
 assert page.evaluate('VHExchange.parseDelimited(\'a,"b,c","d\\n e"\\r\\n1,2,3\')')==[['a','b,c','d\n e'],['1','2','3']]
 click('page','vocab');page.locator('[data-action=select][data-value=vocab-en-0]').check();click('srs-start');page.locator('dialog button[type=submit]').click();page.locator('dialog').wait_for(state='detached');before=db()
 click('import-data');page.locator('#im-text').fill('Từ tiếng Anh\tIPA\tNghĩa\tChủ đề\tCâu ví dụ\nWAKE UP\t/weɪk ʌp/\tThức dậy\tTest\tTest\nbrand new\t/test/\tMới tinh\tTest\t"Example line 1\nExample line 2"\nbrand new\t/test/\tMới tinh\tTest\tTest')
 page.locator('#im-map').click();page.locator('#im-check').click();assert '1 mới' in page.locator('#im-preview').inner_text();assert '2 bỏ qua' in page.locator('#im-preview').inner_text();page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.6-import.png'));page.locator('#im-commit').click();page.locator('dialog').wait_for(state='detached');after=db();assert len(after['items'])==len(before['items'])+1;assert after['srsCycles']==before['srsCycles'];assert after['srsReviews']==before['srsReviews'];assert after['items'][-1]['legacyExample']=='Example line 1\nExample line 2';assert json.loads(page.evaluate("localStorage.getItem('vh-before-last-import')"))==before
 page.locator('#query').fill('moi tinh');assert page.locator('tbody tr').count()==1;page.locator('#query').fill('')
 # XLSX parser with a real compressed workbook, generated with openpyxl (not the app writer).
 from openpyxl import Workbook,load_workbook
 from io import BytesIO
 w=Workbook();w.active.title='EN';w.active.append(['Từ tiếng Anh','IPA','Nghĩa']);w.active.append(['another word','/test/','Từ mới']);ws=w.create_sheet('CN');ws.append(['Chữ Hán','Pinyin','Nghĩa']);ws.append(['新词','xīncí','Từ mới']);bio=BytesIO();w.save(bio)
 click('lang','zh');click('import-data');page.locator('#im-file').set_input_files({'name':'test.xlsx','mimeType':'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet','buffer':bio.getvalue()});page.locator('#im-sheet').wait_for();page.wait_for_function("document.querySelector('#im-sheet').options.length===2");page.locator('#im-sheet').select_option('1');page.locator('#im-map').click();page.locator('#im-map').click();page.locator('#im-check').click();assert '1 mới' in page.locator('#im-preview').inner_text();page.locator('#im-commit').click();page.locator('dialog').wait_for(state='detached');assert db()['items'][-1]['word']=='新词'
 # Verify export bytes with independent parser and Unicode, quotes and line breaks.
 out=page.evaluate('''async()=>Array.from(new Uint8Array(await VHExchange.xlsx([['Chữ Hán','Nghĩa'],['工作','Làm việc\\nDòng 2'],['=1+1','text']]).arrayBuffer()))''');w=load_workbook(BytesIO(bytes(out)));assert w.active['A2'].value=='工作';assert w.active['B2'].value=='Làm việc\nDòng 2';assert w.active['A3'].data_type=='s'
 # Verify actual exported backup and selected-row JSON via intercepting Blob creation.
 page.evaluate("window.captures=[];URL.createObjectURL=(b)=>{captures.push(b);return 'blob:mock'};URL.revokeObjectURL=()=>{};HTMLAnchorElement.prototype.click=function(){}")
 click('export-data');page.locator('#ex-json').click();data=page.evaluate('async()=>JSON.parse(await captures.at(-1).text())');assert data['format']=='vocabulary-hub-content' and 'srsCycles' not in data['data'];page.locator('dialog [data-close]').click();click('page','settings');click('backup');data=page.evaluate('async()=>JSON.parse(await captures.at(-1).text())');assert data['data']==db()
 click('page','vocab');click('import-data');page.locator('#im-text').fill('Từ tiếng Anh\tNghĩa\nwork\tLàm việc\nwork\tCông việc');page.locator('#im-map').click();page.locator('#im-policy').select_option('different');page.locator('#im-check').click();assert '2 mới' in page.locator('#im-preview').inner_text();page.locator('#im-commit').click();page.locator('dialog').wait_for(state='detached');click('page','duplicates');assert '1 nhóm' in page.locator('main').inner_text();page.screenshot(path=str(root.parent/'Vocabulary-Hub-V0.6-duplicates.png'));assert not errors,errors
 b.close()
print('PASS: CSV multiline, TSV preview and duplicates, additive import, existing SRS unchanged, multi-sheet compressed XLSX, independent XLSX readback, JSON content/backup, accent-insensitive search, duplicate scan')
