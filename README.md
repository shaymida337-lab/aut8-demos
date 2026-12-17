# AUT8 Digital – client sites (branch `client-kit`)
One folder per client: `clients/<slug>/client.json` (+ `img/` with images the client owns or licensed).
Each client has its own Cloudflare Pages project `c-<slug>` connected to this branch:
build command `python3 build.py clients/<slug>`, output `clients/<slug>/site`, watch paths `clients/<slug>/*` + `build.py`.
Push a change to a client's folder → only that client's site rebuilds and goes live (~1 min).
Leads: the form opens WhatsApp / e-mail to the owner with the inquiry filled in. AUT8 stores no client or visitor data.
Custom domain: Cloudflare → c-<slug> → Custom domains → add `www.client.co.il`; client's DNS: CNAME www → c-<slug>.pages.dev.
New client: `./new-client.sh <slug>` (see script) after adding the folder.
