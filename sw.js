self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => self.clients.claim());
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.destination === 'audio' || req.headers.has('range') || req.url.includes('/listen/') || req.url.includes('/api/')) {
    return;
  }
  e.respondWith(fetch(req).catch(() => caches.match(req)));
});
