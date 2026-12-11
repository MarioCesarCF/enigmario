/* Tigres e Cabras — service worker: guarda o jogo para abrir sem internet. O PeerJS do online não
   entra aqui: só é baixado quando alguém cria ou entra numa sala.
   Página: rede primeiro (sempre a versão nova quando há internet), cópia guardada sem internet.
   Ícones: cópia guardada primeiro, atualizada em segundo plano. */
const CACHE = 'hub-tigres-e-cabras-v1';
const CORE = ['./', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png',
  'icons/icon-maskable-512.png', 'icons/apple-touch-icon.png', 'icons/favicon-64.png'];

self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const c = await caches.open(CACHE);
    await c.addAll(CORE);
    self.skipWaiting();
  })());
});

self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    // Outros jogos dividem este endereço: só mexe nos caches deste aqui.
    for (const k of await caches.keys())
      if (k.startsWith('hub-tigres-e-cabras-') && k !== CACHE) await caches.delete(k);
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);

  if (req.mode === 'navigate'){                 // a página
    e.respondWith((async () => {
      try {
        const res = await fetch(req, {cache: 'no-cache'});
        if (res.ok){ const c = await caches.open(CACHE); c.put('./', res.clone()); }
        return res;
      } catch {
        return (await caches.match('./')) || Response.error();
      }
    })());
    return;
  }

  const same = url.origin === location.origin;
  if (same){
    e.respondWith((async () => {
      const c = await caches.open(CACHE);
      const hit = await c.match(req, {ignoreSearch: true});
      const net = fetch(req).then(res => { if (res.ok) c.put(req, res.clone()); return res; }).catch(() => null);
      return hit || (await net) || Response.error();
    })());
  }
});
