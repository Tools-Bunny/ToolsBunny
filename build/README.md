# ToolsBunny site: how to change things

- Rebuild everything: `python3 build/content.py`, then `python3 build/build.py` (needs Python + Playwright + Chromium). After the build, run the long-form enrichment and QA commands below. Output goes to the repo root.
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
- Industry pages: `/pest-control-lead-follow-up/`, `/pool-service-lead-follow-up/`, `/landscaping-and-snow-removal-lead-follow-up/`, `/foundation-repair-lead-follow-up/`, and `/lead-follow-up-service-areas-all-50-states/`. `/pool-pest-landscaping-lead-follow-up/` is the shared outdoor-services hub.


## Long-form SEO content and final QA
After rebuilding the static pages, run the post-build enrichment scripts in this order to restore the reviewed long-form sections and metadata:

```bash
python3 build/enrich_pages.py
python3 build/expand_remaining.py
python3 build/final_depth.py
python3 build/finish_2k.py
python3 build/last_mile.py
python3 build/wordcount_finish.py
python3 build/final_static_cleanup.py
python3 build/outdoor_hub_expansion.py
python3 build/write_word_counts.py
python3 build/static_test.py
```

The core homepage, service pages, industry pages, pricing, how-it-works, FAQ, about and service-area hub are written to exceed 2,000 words of main-page content. Utility interfaces (calculator, reminder writer, interactive walkthrough), contact, privacy and terms pages are intentionally kept focused rather than padded with irrelevant text. The word-count report is `build/seo_word_counts.txt`. Run `python3 build/static_test.py` for metadata, link, sitemap, pricing and word-count checks; the browser smoke test remains `node build/test.js http://localhost:8124` after installing Node Playwright.
