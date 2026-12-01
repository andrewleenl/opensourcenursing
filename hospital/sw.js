/* Retires the service worker left by the earlier hospital game at this address. The current
   game keeps nothing offline: this worker deletes the old caches, unregisters itself and reloads
   open pages so they load the new game from the network. */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(k => k.startsWith('ehrsim2d-')).map(k => caches.delete(k)));
    await self.registration.unregister();
    const pages = await self.clients.matchAll({ type: 'window' });
    pages.forEach(p => p.navigate(p.url));
  })());
});
