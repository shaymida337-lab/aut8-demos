# AUT8 Digital – main site (branch `site-main`)
- Push to `site-main` → Cloudflare Pages project **aut8digital-src** builds automatically (static, noindex).
- The public address **https://aut8digital.pages.dev** (project `aut8digital`) runs `_infra/proxy-worker.js`: it serves every page from aut8digital-src (removing the noindex header) and keeps handling `/api/leads` → Google Apps Script with the existing secrets.
- So: edit → push → live in ~1 minute, same URL.
- Rollback: Cloudflare → aut8digital-src → Deployments → previous → "Rollback to this deployment".
