// Copy this file to local.config.js (gitignored) and paste your Maps API key below.
// Do not commit local.config.js.
//
// GCP key setup for local + GitHub Pages:
// - APIs: Maps JavaScript API + Street View Static API (billing enabled)
// - Application restrictions: HTTP referrers, e.g.
//     http://localhost:*   http://127.0.0.1:*   https://sugarsmax.github.io/*
// - Serve HTML over http://localhost (python3 -m http.server), not file://
window.GOOGLE_MAPS_API_KEY = 'YOUR_API_KEY_HERE';