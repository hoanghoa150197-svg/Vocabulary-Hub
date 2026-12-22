'use strict';
const CACHE='vh-shell-v015';
const SHELL=['./index.html','./src/style.css','./src/config.js','./src/exchange.js','./src/transfer.js','./src/share.js','./src/auth.js','./src/app.js','./src/offline.js','./src/language-tools.mjs','./src/ipa-dictionary.mjs','./manifest.webmanifest','./icons/icon-192.png','./icons/icon-512.png'];
const allowed=new Set(SHELL.map(p=>new URL(p,self.registration.scope).href));
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(SHELL))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('vh-shell-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==self.location.origin||!u.href.startsWith(self.registration.scope))return;
// Never cache Auth, API, shared payloads or arbitrary requests.
if(r.mode==='navigate'&&(u.pathname===new URL(self.registration.scope).pathname||u.pathname===new URL('./index.html',self.registration.scope).pathname)){e.respondWith(caches.match(new URL('./index.html',self.registration.scope).href,{cacheName:CACHE}).then(v=>v||fetch(r)));return;}
if(allowed.has(u.href))e.respondWith(caches.open(CACHE).then(async c=>(await c.match(r))||fetch(r)));
});
