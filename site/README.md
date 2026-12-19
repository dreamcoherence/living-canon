# site

The dreamcoherence.com website.

- `public/` is the deployed front end: one page (`index.html`) that serves every route, with its images, icons, `_redirects`, `robots.txt` and `sitemap.xml`. It was pulled from production on 2026-12-19, so it matches what was live.
- `netlify/functions/` is **stale**. Production runs newer Seven Nights functions and letters than this folder holds (DECISION_LOG A1, 2026-12-15). Do not deploy this folder, and do not link the Netlify site to this repository, until the production functions are copied in. A deploy that leaves them out stops Seven Nights.

## Deploying a front-end change

Deploy the same way the site was last deployed, from the folder that also holds the production functions. Copy the changed files from `public/` into that folder, then deploy. After deploying, check: the home page loads, `/practice` loads, a test signup gets the Orientation email.

## Palette (Visual Canon, 16 Dec 2026)

Parchment `#FAF7F0` ground · Champagne `#E5D3BE` and Luminous Gold `#ECCD7C` light · Ink `#111111` text · Deep Umber `#73532D` for small accent text · Gold `#C49A4F` and Soft Gold `#D8B978` for marks, rules and the button. Gold is never used for body or small text on parchment (it fails contrast).
