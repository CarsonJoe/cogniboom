// Cogniboom offline support. Network first for everything on this site, so new stories and site changes show up
// as soon as you're online; when offline, the last copy that loaded is served instead.
// The search model (jsdelivr, Hugging Face) is left to the browser's own HTTP cache.
const CACHE = "cogniboom-v1";
const SHELL = ["./", "index.html", "about.html", "style.css", "query.js", "search.js", "data/index.json", "fonts/fonts.css", "manifest.webmanifest", "icons/icon-192.png"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin) return;
  e.respondWith(
    fetch(e.request, { cache: "no-cache" })  // revalidate, so new HTML never meets a stale style.css
      .then((res) => {
        if (res.ok) { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(e.request, copy)); }
        return res;
      })
      .catch(() => caches.match(e.request, { ignoreSearch: true })
        .then((hit) => hit || (e.request.mode === "navigate" ? caches.match("index.html") : Response.error())))
  );
});
