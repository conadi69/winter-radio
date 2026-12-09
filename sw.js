self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => self.clients.claim());
self.addEventListener('fetch', e => {
  // Network-first: the stream and now-playing data are never cached.
  e.respondWith(fetch(e.request).catch(() => caches.match(e.request)));
});
