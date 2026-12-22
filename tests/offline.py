from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
root=Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);c=b.new_context();page=c.new_page()
  page.route('https://cdn.jsdelivr.net/**',lambda r:r.abort())
  page.goto(url);page.evaluate('navigator.serviceWorker.ready');page.wait_for_function('!!navigator.serviceWorker.controller')
  page.evaluate('''async()=>{await VHOffline.save('account-a',{items:[1]},{revision:2});await VHOffline.save('account-b',{items:[2]},{revision:3});await VHOffline.save('account-a',{items:[3]},{revision:2});}''')
  assert page.evaluate("async()=> (await VHOffline.read('account-a')).state.items[0]")==3
  assert page.evaluate("async()=> (await VHOffline.read('account-b')).state.items[0]")==2
  assert page.evaluate("async()=> (await caches.open('vh-shell-v011')).keys().then(x=>x.length)")==14
  c.set_offline(True);page.reload();page.wait_for_selector('#auth-gate');assert page.locator('#app').is_hidden()
  assert page.evaluate("async()=> (await VHOffline.read('account-a')).state.items[0]")==3
  b.close()
 print('PASS: real IndexedDB isolation and persistence, service worker shell, offline reload, locked authentication')
finally: server.shutdown()
