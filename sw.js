/* Śāstrasvam Offline Service Worker (Network-first for code, SWR for datasets) */
const CACHE_NAME = "sastrasvam-v65";
const CORE_ASSETS = [
  "/",
  "/dhatu",
  "/avyaya",
  "/index.html",
  "/styles.css",
  "/sastrasvam_cache.js",
  "/app.js",
  "/avyaya.js",
  "/anti_procrastination.js",
  "/vakyatra_suite.js",
  "/sastrasvam_peak.js",
  "/grammar_decks.js",
  "/homepage.js",
  "/sastrasvam_worldclass.js",
  "/sastrasvam_verbavia_ui.js",
  "/sastrasvam_conjugation_scroll.js",
  "/sastrasvam_card_dialog.js",
  "/data/vsn_morphology.json",
  "/sastrasvam_reader.js",
  "/sastrasvam_sandhi.js",
  "/sastrasvam_upasarga.js",
  "/sastrasvam_active_recall.js",
  "/sastrasvam_sprints.js",
  "/sastrasvam_prakriya.js",
  "/sastrasvam_anvaya.js",
  "/sastrasvam_distinct_options.js",
  "/sastrasvam_quiz_explainer.js",
  "/sastrasvam_cloud.js",
  "/sastrasvam_public.js",
  "/sastrasvam_ticker.js",
  "/favicon.svg",
  "/manifest.json",
  "/data/dhatus.json",
  "/data/avyayas.json",
  "/data/vyakarana_rules.json",
  "/data/grammar_modules.json"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(CORE_ASSETS).catch(() => {}))
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  // Stale-while-revalidate for JSON data files
  if (url.pathname.startsWith("/data/")) {
    event.respondWith(
      caches.open(CACHE_NAME).then((cache) =>
        cache.match(req).then((cached) => {
          const fetchPromise = fetch(req)
            .then((netRes) => {
              if (netRes && netRes.ok) cache.put(req, netRes.clone());
              return netRes;
            })
            .catch(() => cached);
          return cached || fetchPromise;
        })
      )
    );
    return;
  }

  // Network-first for HTML/CSS/JS so Git pushes appear immediately
  event.respondWith(
    fetch(req)
      .then((netRes) => {
        if (netRes && netRes.ok) {
          const copy = netRes.clone();
          caches.open(CACHE_NAME).then((c) => c.put(req, copy));
        }
        return netRes;
      })
      .catch(() => caches.match(req).then((r) => r || caches.match("/index.html")))
  );
});
