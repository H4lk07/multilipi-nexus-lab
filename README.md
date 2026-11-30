# MultiLipi Nexus — Extreme Edge & Complex Feature Stress Lab

A high-complexity multi-page web application engineered to rigorously test, probe, and stress-test every edge case, security boundary, and DOM manipulation challenge for translation engines and internationalization proxies.

---

## 🚀 1-Click Deployment

This repository is pre-configured with zero build configuration for all major hosting platforms:

### Deploy to Vercel
1. Go to [vercel.com/new](https://vercel.com/new).
2. Import this repository.
3. Click **Deploy** (No build command needed, static files and rewrites are pre-configured in `vercel.json`).

### Deploy to Cloudflare Pages
1. Go to the Cloudflare Dashboard &rarr; **Workers & Pages** &rarr; **Create application** &rarr; **Pages**.
2. Connect to Git & select this repository.
3. Framework preset: **None** (Root directory: `/`, Output directory: `/`).
4. Click **Save and Deploy** (`_headers` and `_redirects` handle routing automatically).

### Deploy to Netlify
1. Go to [app.netlify.com/start](https://app.netlify.com/start).
2. Connect to Git & select this repository.
3. Click **Deploy site** (`netlify.toml` handles routing and headers).

---

## 🧪 Included Stress Modules

1. **Shadow DOM & Mutation Stress** (`/pages/dynamic_dom_and_shadow.html`):
   - ShadowRoot v1 encapsulated Web Component (`<nexus-shadow-card>`).
   - Dynamic `MutationObserver` telemetry generator inserting live nodes every 2.5s.
   - Real-time virtual state and currency calculator ($USD, €EUR, £GBP, ¥JPY, ₹INR).

2. **Forms, Nonces & Security Boundaries** (`/pages/forms_and_security.html`):
   - 64-char SHA-256 hidden CSRF token nonces (`<input type="hidden" name="csrf_token">`).
   - Sensitive password fields and masked payment cards with strict `.notranslate` / `data-multilipi-ignore="true"`.
   - Dynamic form validation error banners.

3. **Typography & Bidirectional (BiDi) Stress** (`/pages/typography_and_bidi.html`):
   - Mixed LTR and RTL streams (Arabic / Hebrew text embedded with inline English code spans).
   - KaTeX / LaTeX mathematical formulas ($$\oint \mathbf{B} \cdot d\boldsymbol{\ell}$$).
   - East Asian vertical text orientation (`writing-mode: vertical-rl`).
   - German compound words with CSS ellipsis clipping.

4. **SVG Vectors, Canvas & Media Dictionary** (`/pages/svg_canvas_media.html`):
   - Embedded SVG vector `<text>` coordinates (`x`, `y`).
   - Dynamic HTML5 2D Canvas bitmap rendering context.
   - Media swapping via `data-multilipi-media-src` JSON dictionaries.
   - Accessible `aria-label` screen-reader attributes.

5. **SEO, Nested JSON-LD & LLMs.txt** (`/pages/seo_schema_llms.html`):
   - Multi-entity schema.org `@graph` (`BreadcrumbList` + `FAQPage`).
   - Alternate hreflang clusters and OpenGraph locale tags.
   - Standard `/llms.txt` endpoint for AI agents and LLM crawlers.

---

## 💻 Running Locally

```bash
# Run with Python:
python server.py --port 8088

# Or with Node.js:
npx serve .
```

Open `http://127.0.0.1:8088/` in your browser.

---

## 🌐 Connecting to MultiLipi Dashboard

1. Register this site domain in your [MultiLipi Dashboard](https://dashboard.multilipi.com).
2. Add your MultiLipi script tag into `<head>`:
```html
<script src="https://script-cdn.multilipi.com/static/JS/page_translations.js" multilipi-key="YOUR_API_KEY" mode="auto" data-pos-x="50" data-pos-y="50" crossorigin="anonymous" defer></script>
```
3. Test live translation across subpaths (e.g. `/sq/`, `/ja/`, `/da/`, `/ar/`, `/hi/`).
