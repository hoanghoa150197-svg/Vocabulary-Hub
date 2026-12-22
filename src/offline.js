'use strict';
(()=>{
// IndexedDB journal is a secondary backup, not an authentication credential.
let dbPromise, queue=Promise.resolve();
function open(){if(!dbPromise)dbPromise=new Promise((ok,no)=>{const r=indexedDB.open('vh-offline-v1',1);r.onupgradeneeded=()=>r.result.createObjectStore('snapshots');r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error);r.onblocked=()=>no(Error('IndexedDB blocked'));});return dbPromise;}
async function transaction(mode,fn){const db=await open();return new Promise((ok,no)=>{const t=db.transaction('snapshots',mode),r=fn(t.objectStore('snapshots'));t.oncomplete=()=>ok(r.result);t.onabort=t.onerror=()=>no(t.error||Error('IndexedDB transaction failed'));});}
window.VHOffline={save(key,state,meta){const entry={state:JSON.parse(JSON.stringify(state)),meta:JSON.parse(JSON.stringify(meta)),savedAt:new Date().toISOString()};const job=queue.catch(()=>{}).then(()=>transaction('readwrite',s=>s.put(entry,key)));queue=job;return job;},read:key=>transaction('readonly',s=>s.get(key)),flush:()=>queue};
if('serviceWorker' in navigator && /^https?:$/.test(location.protocol)) window.addEventListener('load',()=>{navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('PWA unavailable',e.message));});
})();
