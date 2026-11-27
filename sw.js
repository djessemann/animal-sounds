// Offline support. The whole app (sounds, photos, font) lives inside index.html,
// so storing these few files is enough to run with no connection.
// Bump CACHE whenever any file changes so installed apps pick up the new version.
var CACHE = 'animal-sounds-v6';
var FILES = [
  './',
  './index.html',
  './manifest.json',
  './icon.svg',
  './favicon.svg',
  './favicon-32.png',
  './apple-touch-icon.png',
  './icon-192.png',
  './icon-512.png',
  './icon-maskable-512.png'
];

self.addEventListener('install', function (e) {
  e.waitUntil(
    caches.open(CACHE)
      .then(function (c) { return c.addAll(FILES.map(function (u) { return new Request(u, { cache: 'reload' }); })); })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys().then(function (names) {
      return Promise.all(names.filter(function (n) { return n !== CACHE; }).map(function (n) { return caches.delete(n); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;

  // The page: open instantly from the stored copy, and refresh that copy in the
  // background when online so the next launch has any update.
  if (req.mode === 'navigate') {
    e.respondWith(
      caches.open(CACHE).then(function (c) {
        return c.match('./index.html').then(function (hit) {
          var net = fetch('./index.html', { cache: 'no-cache' }).then(function (res) {
            if (res.ok) c.put('./index.html', res.clone());
            return res;
          });
          if (hit) { e.waitUntil(net.catch(function () {})); return hit; }
          return net;
        });
      })
    );
    return;
  }

  // Everything else: stored copy first, network as a fallback.
  e.respondWith(
    caches.match(req, { ignoreSearch: true }).then(function (hit) {
      return hit || fetch(req).then(function (res) {
        if (res.ok) { var copy = res.clone(); caches.open(CACHE).then(function (c) { c.put(req, copy); }); }
        return res;
      });
    })
  );
});
