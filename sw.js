const CACHE='KitchenLog-0.1.0-alpha.1';
const FILES=['./','./index.html','./manifest.webmanifest','./src/style.css','./src/core.js','./src/store.js','./src/icons.js','./src/app.js','./icons/icon-192.png','./icons/icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('KitchenLog-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin||!u.href.startsWith(self.registration.scope))return;const allowed=FILES.map(f=>new URL(f,self.registration.scope).href);if(!allowed.includes(u.href)&&r.mode!=='navigate')return;e.respondWith(caches.open(CACHE).then(async c=>{if(r.mode==='navigate'){return (await c.match('./index.html'))||fetch(r)}return (await c.match(r))||fetch(r)}));});
