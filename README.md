# AUT8 Digital – main site (branch `site-main`)
Push to this branch → Cloudflare Pages project `aut8digital-src` deploys automatically → live at https://aut8digital.pages.dev
(the `aut8digital` project serves `_infra/proxy-worker.js`, which proxies static files from aut8digital-src and keeps handling `/api/leads`).
Rollback: Cloudflare dashboard → aut8digital-src → Deployments → previous → Rollback.
