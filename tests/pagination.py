from pathlib import Path
from playwright.sync_api import sync_playwright
from time import perf_counter
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<div id="app"></div>');page.add_style_tag(content=(root/'src/style.css').read_text());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 for f in ['config.js','exchange.js','app.js']:page.add_script_tag(content=(root/'src'/f).read_text())
 data=page.evaluate("JSON.parse(localStorage.getItem('vh-local-v02'))")
 data['items'] += [dict(id=f'bench-{i}',key='memory|en',tab='sentences',word=f'Benchmark {i:05d}',meaning='Test',phon='',extra='',topicId=None) for i in range(5000)]
 page.evaluate("d=>localStorage.setItem('vh-local-v02',JSON.stringify(d))",data)
 # Load a fresh app closure without retaining old listeners.
 new=b.new_page();new.on('pageerror',lambda e:errors.append(str(e)));new.set_content('<div id="app"></div>');new.add_style_tag(content=(root/'src/style.css').read_text());new.evaluate("d=>Object.defineProperty(window,'localStorage',{value:{data:{'vh-local-v02':JSON.stringify(d)},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})",data)
 for f in ['config.js','exchange.js','app.js']:new.add_script_tag(content=(root/'src'/f).read_text())
 t=perf_counter();new.locator('[data-action=page][data-value=memory]').first.click();new.locator('tbody tr').first.wait_for();elapsed=perf_counter()-t
 assert new.locator('tbody tr').count()==100
 new.locator('[data-action=page-next]').click();assert new.locator('tbody tr').first.locator('td').nth(1).inner_text()=='101'
 new.locator('[data-action=select-all]').check();assert '5000' not in new.locator('#count').inner_text() or 'đã chọn' in new.locator('#count').inner_text()
 assert new.locator('tbody input').count()==100 and new.locator('tbody input:checked').count()==100
 total=len([r for r in data['items'] if r['key']=='memory|en' and r['tab']=='sentences' and not r.get('deleted')]);assert f'{total} đã chọn' in new.locator('#count').inner_text()
 new.locator('#query').fill('Benchmark 04999');assert new.locator('tbody tr').count()==1;assert new.locator('tbody tr').first.locator('td').nth(1).inner_text()=='1'
 assert not errors,errors
 print(f'PASS pagination: {total} records, 100 DOM rows, first render including click {elapsed:.2f}s, next-page numbering, full filtered selection, search reset')
 b.close()
