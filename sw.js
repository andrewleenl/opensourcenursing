/* Keeps a copy of the pages a reader has opened, so they still open without internet.
   Cloudflare serves every page without ".html" (/ehrsim.html redirects to /ehrsim, /index.html to /).
   A browser refuses a stored redirect as a page, so each page is stored and looked up under its one real address. */
const CACHE_NAME = 'osn-pwa-v4';
const OFFLINE_PAGE = '/offline'; // stored when this file changes: after an edit to offline.html, raise this number so devices fetch it again: 2
// Big game builds are never kept offline (each is about 10 MB or more).
// Nothing from the faculty section is kept on a device either: it opens only with the access code.
const SKIP_PREFIXES = ['/hospital/', '/games/', '/faculty'];
const CORE_ASSETS = [
  '/',
  OFFLINE_PAGE,
  '/manifest.json',
  '/icon.svg?v=3',
  '/icon-192.png?v=3'
];

// The address a page is stored under: no "index.html", no ".html", no "?..." part
function pageKey(url) {
  return url.origin + url.pathname.replace(/\/index(\.html)?$/, '/').replace(/\.html$/, '');
}

// A copy that is no longer marked as redirected, which a browser would refuse to show as a page
function plainCopy(res) {
  if (!res.redirected) return Promise.resolve(res.clone());
  return res.clone().blob().then(body => new Response(body, { status: 200, headers: res.headers }));
}

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => Promise.all(CORE_ASSETS.map(address =>
      fetch(address, { cache: 'no-cache' }).then(res => {
        if (!res.ok) throw new Error(address + ': ' + res.status);
        return plainCopy(res).then(copy => cache.put(address, copy));
      })
    )))
  );
  // The logo on the offline page. The names come from the page itself, so a new logo needs no change here.
  event.waitUntil(
    fetch(OFFLINE_PAGE).then(res => res.text()).then(html => {
      const pictures = [...new Set(html.match(/\/assets\/img\/[\w./-]+/g) || [])];
      return caches.open(CACHE_NAME).then(cache => cache.addAll(pictures));
    }).catch(() => {})
  );
  self.skipWaiting();
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k.startsWith('osn-pwa-') && k !== CACHE_NAME).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
      .then(keepOpenPages)
  );
});

// A page that is open when this file first takes over was fetched before a copy could be kept, so it did not open
// without internet until it had been opened a second time. (The simulators are caught by this:
// they are large, so they are stored when a reader opens one, not for every visitor.) Keep a copy of every page that is open now.
function keepOpenPages() {
  return self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(list => Promise.all(list.map(client => {
    const url = new URL(client.url);
    if (url.origin !== location.origin || /\.(pptx|pdf|docx|zip)$/.test(url.pathname) || SKIP_PREFIXES.some(p => url.pathname.startsWith(p))) return null;
    return fetch(url.pathname + url.search)
      .then(res => res.status === 200 ? plainCopy(res).then(copy => caches.open(CACHE_NAME).then(cache => cache.put(pageKey(url), copy))) : null)
      .catch(() => {});
  })));
}

self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET') return;

  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  // Large downloads (.pptx, .pdf, .docx, .zip) are left to the browser so a student's device does not fill up
  if (/\.(pptx|pdf|docx|zip)$/.test(url.pathname)) return;
  if (SKIP_PREFIXES.some(p => url.pathname.startsWith(p))) return;

  const isPage = req.mode === 'navigate';
  const key = isPage ? pageKey(url) : req;

  // Pictures and fonts in /assets/ have a fingerprint in their name, so a stored copy is never out of date
  if (url.pathname.startsWith('/assets/')) {
    event.respondWith(caches.match(req).then(hit => hit || fromNetwork(event, req, key)));
    return;
  }

  // Everything else: the newest version from the network, or the stored copy without internet
  event.respondWith(
    fromNetwork(event, req, key).catch(() =>
      caches.match(key, { ignoreSearch: true }).then(hit =>
        hit || (isPage ? caches.match(OFFLINE_PAGE) : undefined) || Response.error())
    )
  );
});

function fromNetwork(event, req, key) {
  return fetch(req).then(res => {
    if (res.status === 200) {
      const copy = plainCopy(res);
      event.waitUntil(copy.then(c => caches.open(CACHE_NAME).then(cache => dropOldIndex(cache, key).then(() => cache.put(key, c)))).catch(() => {}));
    }
    return res;
  });
}

// The search index (one file for each book) and the Mixed Practice questions get a new name with each update. Keep only the newest of each on the device.
function indexKind(path) { return path.replace(/-[0-9a-f]+\.json$/, ''); }   // /assets/search/search-m-77770af4dd.json: /assets/search/search-m
function dropOldIndex(cache, key) {
  const name = new URL(typeof key === 'string' ? key : key.url, self.location.origin).pathname;
  const folder = ['/assets/search/', '/assets/practice/'].find(f => name.startsWith(f));
  if (!folder) return Promise.resolve();
  return cache.keys().then(all => Promise.all(all.filter(r => {
    const other = new URL(r.url).pathname;
    // "/assets/search/search" is the index in one file, used until December 2026
    return other !== name && (indexKind(other) === indexKind(name) || (folder === '/assets/search/' && indexKind(other) === '/assets/search/search'));
  }).map(r => cache.delete(r))));
}
