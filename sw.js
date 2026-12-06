const CACHE_NAME = 'osn-pwa-v1';
// Big game builds are never kept offline (each is about 10 MB or more)
const SKIP_PREFIXES = ['/hospital/', '/games/'];
const CORE_ASSETS = [
  './',
  './index.html',
  './ehrsim.html',
  './manifest.json',
  './icon.svg',
  './icon-192.png',
  './icon-512.png'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(CORE_ASSETS))
  );
  self.skipWaiting();
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k)))
    ).then(() => caches.open(CACHE_NAME)).then(cache =>
      // Remove game files that an earlier version of this worker stored
      cache.keys().then(reqs => Promise.all(reqs
        .filter(r => SKIP_PREFIXES.some(p => new URL(r.url).pathname.startsWith(p)))
        .map(r => cache.delete(r))))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET') return;

  const url = new URL(req.url);

  // Skip caching large binary downloads (.pptx, .pdf) so student device storage isn't exhausted
  if (url.pathname.endsWith('.pptx') || url.pathname.endsWith('.pdf')) {
    return;
  }

  // Games in /hospital/ and /games/ are large; let the browser handle them without filling the offline cache
  if (SKIP_PREFIXES.some(p => url.pathname.startsWith(p))) {
    return;
  }

  // Network-first for HTML pages and local assets, falling back to cache when offline
  event.respondWith(
    fetch(req)
      .then(networkRes => {
        if (networkRes && networkRes.status === 200 && url.origin === location.origin) {
          const copy = networkRes.clone();
          caches.open(CACHE_NAME).then(cache => cache.put(req, copy));
        }
        return networkRes;
      })
      .catch(() => caches.match(req).then(cached => cached || caches.match('./index.html')))
  );
});
