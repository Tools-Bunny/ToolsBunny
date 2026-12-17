# ToolsBunny site: how to change things

- Rebuild everything: `python3 build/build.py` (needs Python + playwright/chromium). Output goes to the repo root.
- Page text and the Privacy/Terms text: `build/src/app.js`. Titles and descriptions: `build/src/pages.json`.
- Company name, address, phone, governing law, form endpoint: `config.js`, then rebuild.
- Styles: `build/src/app.css`. Icons and share image: `python3 build/make_assets.py`.
- Tests (CSP enforced): `python3 build/serve_test.py . 8124 &` then `node build/test.js http://localhost:8124`.
- Hardened form handler for Google Apps Script: `build/apps-script/Code.gs` (not deployed; paste and redeploy yourself).
- Netlify: `_headers` (security headers, cache) and `_redirects` (/admin -> /back-office, hides /build).

## Search-query content (added)
- Source of truth for the page text: `build/content_trades.py` (per-trade wording) and `build/content.py` (page templates, tables, FAQs, areas page). Edit, then run `python3 build/content.py` followed by `python3 build/build.py`.
- `content.py` reads the Locations sheet of `build/data/ToolsBunny_Search_Query_Matrix.xlsx` (needs `pip install openpyxl`). The generated `build/src/content.js` is used only while building; the built pages already contain the text.
- `python3 build/coverage.py` checks how many queries from the matrix are covered by the built pages (word-presence check, not a ranking prediction).
- New pages: /pest-control/, /pool-service/, /landscaping/, /foundation-repair/, /areas/. /outdoor/ is now a short hub for the three outdoor trades.
