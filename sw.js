// Service worker de la Foot Cup de Simon.
// Tout le jeu (page, bibliothèque 3D, polices, icônes) est mis en cache à l'installation :
// il fonctionne ensuite entièrement hors ligne, rien n'est chargé depuis internet.
// Pour publier une nouvelle version du jeu, augmenter VERSION : les appareils récupèrent
// la mise à jour au lancement suivant (quand ils ont du réseau).
const VERSION = 'foot-cup-v4';
const FILES = [
  './',
  'index.html',
  'manifest.webmanifest',
  'vendor/three.min.js',
  'vendor/fonts/LilitaOne-Regular.woff',
  'vendor/fonts/Nunito-600.woff',
  'vendor/fonts/Nunito-800.woff',
  'icons/icon-192.png',
  'icons/icon-512.png',
  'icons/maskable-512.png',
  'icons/apple-touch-icon.png',
  'icons/favicon-32.png'
];

self.addEventListener('install', event => {
  event.waitUntil(caches.open(VERSION).then(cache => cache.addAll(FILES)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== self.location.origin) return;
  // Cache d'abord : le jeu démarre instantanément, avec ou sans réseau
  event.respondWith((async () => {
    const cache = await caches.open(VERSION);
    const hit = await cache.match(req, { ignoreSearch: true }) ||
      (req.mode === 'navigate' ? await cache.match('index.html') : undefined);
    if (hit) return hit;
    try {
      const res = await fetch(req);
      if (res.ok) cache.put(req, res.clone());
      return res;
    } catch (e) {
      return Response.error();
    }
  })());
});
