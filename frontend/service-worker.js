/**
 * RozgarOne Official Service Worker (v3)
 * Bulletproof offline handling, fast caching, and PWA installation support
 * Zero ERR_FAILED guarantee
 */

const CACHE_NAME = 'rozgarone-pwa-v9-20261026-clickablelinks';

const PRECACHE_ASSETS = [
  '/',
  '/favicon.ico',
  '/index.html',
  '/download-app.html',
  '/manifest.json',
  '/assets/favicon-32x32.png',
  '/assets/favicon-48x48.png',
  '/assets/icon-192x192.png',
  '/assets/icon-512x512.png',
  '/assets/theme.js',
  '/assets/dark-mode.css',
  '/assets/ai-chat.js'
];

// Install: precache critical assets & activate immediately
self.addEventListener('install', (event) => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return cache.addAll(PRECACHE_ASSETS).catch((err) => {
        console.warn('[SW] Precache asset warning:', err);
      });
    })
  );
});

// Activate: clean up ALL old caches and claim clients immediately
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) => {
      return Promise.all(
        keys.map((key) => {
          if (key !== CACHE_NAME) {
            console.log('[SW] Deleting old cache:', key);
            return caches.delete(key);
          }
        })
      );
    }).then(() => self.clients.claim())
  );
});

// Fetch event listener
self.addEventListener('fetch', (event) => {
  const req = event.request;
  const url = new URL(req.url);

  // Ignore non-GET requests or non-HTTP protocols (e.g. chrome-extension://)
  if (req.method !== 'GET' || !url.protocol.startsWith('http')) {
    return;
  }

  // 1. Navigation requests (HTML page loads) - Network First with Cache & Offline Fallback
  if (req.mode === 'navigate') {
    event.respondWith(
      fetch(req)
        .then((response) => {
          if (response && response.status === 200) {
            const copy = response.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(req, copy)).catch(() => {});
          }
          return response;
        })
        .catch(async () => {
          // Network failed (offline or network blip) -> check cache
          const cached = await caches.match(req);
          if (cached) return cached;
          const cachedHome = (await caches.match('/index.html')) || (await caches.match('/'));
          if (cachedHome) return cachedHome;

          // Safe fallback - NEVER return undefined to avoid ERR_FAILED
          return new Response(
            `<!DOCTYPE html>
            <html lang="hi">
            <head>
              <meta charset="UTF-8">
              <meta name="viewport" content="width=device-width, initial-scale=1.0">
              <title>RozgarOne - Offline</title>
              <style>
                body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; text-align: center; padding: 40px 20px; background: #0f172a; color: #f8fafc; }
                .card { max-width: 420px; margin: 40px auto; background: #1e293b; padding: 32px 24px; border-radius: 16px; border: 1px solid #334155; }
                h2 { color: #60a5fa; margin-bottom: 8px; font-size: 22px; }
                p { color: #94a3b8; font-size: 14px; line-height: 1.6; }
                .btn { display: inline-block; margin-top: 20px; background: #2563eb; color: #fff; font-weight: bold; padding: 12px 28px; border-radius: 10px; text-decoration: none; border: none; cursor: pointer; font-size: 15px; }
                .btn:hover { background: #1d4ed8; }
              </style>
            </head>
            <body>
              <div class="card">
                <h2>RozgarOne - Network Issue</h2>
                <p>Internet connection slow ya offline hai. Kripya apna connection check karke dobara refresh karein.</p>
                <button class="btn" onclick="location.reload()">Dobara Koshish Karein (Refresh)</button>
                <div style="margin-top:16px;">
                  <a href="https://rozgarone.online/" style="color:#38bdf8;font-size:13px;text-decoration:none;">rozgarone.online par jayein &rarr;</a>
                </div>
              </div>
            </body>
            </html>`,
            { headers: { 'Content-Type': 'text/html; charset=utf-8' } }
          );
        })
    );
    return;
  }

  // 2. Dynamic JSON & JavaScript data files (news.json, home_data.js, epaper_data.js) - Network First
  if (url.pathname.endsWith('.json') || url.pathname.endsWith('home_data.js') || url.pathname.endsWith('epaper_data.js')) {
    event.respondWith(
      fetch(req)
        .then((response) => {
          if (response && response.status === 200) {
            const copy = response.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(req, copy)).catch(() => {});
          }
          return response;
        })
        .catch(async () => {
          const cached = await caches.match(req);
          if (cached) return cached;
          return new Response('{}', { status: 200, headers: { 'Content-Type': 'application/json' } });
        })
    );
    return;
  }

  // 3. Static assets (images, fonts, stylesheets, scripts) - Cache First with Network Fallback
  event.respondWith(
    caches.match(req).then((cached) => {
      if (cached) return cached;
      return fetch(req).then((response) => {
        if (response && response.status === 200) {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(req, copy)).catch(() => {});
        }
        return response;
      }).catch(() => {
        // Fallback for missing static assets - return empty response instead of failing
        return new Response('', { status: 408, statusText: 'Request Timeout' });
      });
    })
  );
});
