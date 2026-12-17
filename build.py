#!/usr/bin/env python3
"""AUT8 Digital – client site builder.
Usage: python3 build.py clients/<slug>   -> writes clients/<slug>/site/ (deployable static site)
Config: clients/<slug>/client.json   Images: clients/<slug>/img/ (only images the client owns or licensed)
Leads: the form never sends data to AUT8. It opens WhatsApp (or e-mail) to the OWNER with the inquiry
pre-filled, so each client's leads go only to that client and nothing is stored by AUT8."""
import json, sys, os, shutil, html, urllib.parse
d = sys.argv[1]; c = json.load(open(os.path.join(d, 'client.json'), encoding='utf-8'))
E = lambda s: html.escape(str(s), quote=True)
out = os.path.join(d, 'site'); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
if os.path.isdir(os.path.join(d, 'img')): shutil.copytree(os.path.join(d, 'img'), os.path.join(out, 'img'))
wa = c.get('whatsapp', '')          # international, digits only, e.g. 972501234567 (mobile only)
tel = c['phone']; url = c.get('url') or f"https://{c['project']}.pages.dev/"
robots = 'noindex,nofollow' if c.get('test') else 'index,follow'
color = c.get('color', '#0f4c81')
imgs = [f for f in sorted(os.listdir(os.path.join(out, 'img')))] if os.path.isdir(os.path.join(out, 'img')) else []
hero_img = f'<img class="hero-img" src="img/{E(imgs[0])}" alt="{E(c["name"])}" width="640" height="420" loading="eager">' if imgs else ''
gallery = ''.join(f'<img src="img/{E(f)}" alt="{E(c["name"])} – עבודה" loading="lazy" width="400" height="300">' for f in imgs[1:7])
schema = {"@context": "https://schema.org", "@type": c.get('schema_type', 'LocalBusiness'), "name": c['name'], "telephone": tel,
          "url": url, "areaServed": c.get('area', ''), "description": c.get('tagline', '')}
if c.get('hours'): schema["openingHours"] = c['hours_schema'] if c.get('hours_schema') else None
schema = {k: v for k, v in schema.items() if v}
svc = ''.join(f'<li>{E(s)}</li>' for s in c['services'])
wa_btn = f'<a class="btn wa" href="https://wa.me/{wa}?text={urllib.parse.quote("שלום, הגעתי דרך האתר ואשמח לקבל פרטים")}" rel="noopener">וואטסאפ</a>' if wa else ''
page = f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(c["name"])} – {E(c.get("tagline",""))}</title><meta name="description" content="{E(c.get("description", c.get("tagline","")))}">
<meta name="robots" content="{robots}"><link rel="canonical" href="{E(url)}"><meta name="theme-color" content="{color}">
<meta property="og:title" content="{E(c["name"])}"><meta property="og:description" content="{E(c.get("tagline",""))}"><meta property="og:type" content="website"><meta property="og:url" content="{E(url)}">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
<style>:root{{--c:{color}}}*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Arial,sans-serif;color:#0f172a;line-height:1.7;background:#fff}}
a{{color:var(--c)}}.w{{max-width:1000px;margin:auto;padding:0 20px}}header{{background:var(--c);color:#fff;position:sticky;top:0;z-index:10}}header .w{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 20px;flex-wrap:wrap}}
.logo{{font-weight:800;font-size:21px}}header a{{color:#fff;font-weight:700;text-decoration:none;border:2px solid #fff6;padding:7px 14px;border-radius:999px}}
.hero{{padding:48px 0 36px;background:linear-gradient(180deg,#f1f5f9,#fff)}}.hero .w{{display:grid;gap:28px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));align-items:center}}
h1{{font-size:clamp(28px,6vw,44px);line-height:1.2;margin:0 0 10px}}.sub{{font-size:19px;color:#334155;margin:0 0 18px}}.hero-img{{width:100%;height:auto;border-radius:18px;object-fit:cover}}
.btn{{display:inline-block;padding:13px 22px;border-radius:12px;font-weight:700;text-decoration:none;margin:4px 0 4px 8px}}.wa{{background:#16a34a;color:#fff}}.call{{background:var(--c);color:#fff}}
section{{padding:40px 0}}h2{{font-size:26px;margin:0 0 16px}}ul.svc{{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}}ul.svc li{{border:1px solid #e2e8f0;border-radius:14px;padding:14px 16px;font-weight:600;box-shadow:0 2px 10px #0f172a0d}}
.gal{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}}.gal img{{width:100%;height:auto;border-radius:12px;object-fit:cover}}
form{{display:grid;gap:12px;max-width:520px;border:1px solid #e2e8f0;border-radius:16px;padding:20px}}input,textarea{{font:inherit;padding:12px;border:1px solid #cbd5e1;border-radius:10px;width:100%}}
form button{{font:inherit;font-weight:700;border:0;border-radius:12px;padding:13px;cursor:pointer}}.note{{font-size:13px;color:#64748b}}footer{{background:#0f172a;color:#cbd5e1;padding:24px 0;font-size:14px}}footer a{{color:#fff}}
.fab{{position:fixed;bottom:18px;left:18px;background:#16a34a;color:#fff;border-radius:999px;padding:12px 16px;font-weight:700;text-decoration:none;box-shadow:0 8px 24px #0004}}
:focus-visible{{outline:3px solid #f59e0b;outline-offset:2px}}</style></head><body>
<a href="#main" style="position:absolute;right:-999px" onfocus="this.style.right='8px'">דילוג לתוכן</a>
<header><div class="w"><div class="logo">{E(c["name"])}</div><a href="tel:{E(tel)}">{E(tel)}</a></div></header>
<main id="main"><div class="hero"><div class="w"><div><h1>{E(c["name"])}</h1><p class="sub">{E(c.get("tagline",""))}{(" · " + E(c["area"])) if c.get("area") else ""}</p>
{f'<p>שעות פעילות: {E(c["hours"])}</p>' if c.get("hours") else ''}{wa_btn}<a class="btn call" href="tel:{E(tel)}">התקשרו עכשיו</a></div>{hero_img}</div></div>
<section><div class="w"><h2>השירותים שלנו</h2><ul class="svc">{svc}</ul></div></section>
{f'<section><div class="w"><h2>אודות</h2><p>{E(c["about"])}</p></div></section>' if c.get("about") else ''}
{f'<section><div class="w"><h2>עבודות</h2><div class="gal">{gallery}</div></div></section>' if gallery else ''}
<section id="contact"><div class="w"><h2>השאירו פרטים</h2>
<form id="lead" data-wa="{E(wa)}" data-mail="{E(c.get("email",""))}" data-biz="{E(c["name"])}">
<label>שם<input name="name" required autocomplete="name"></label><label>טלפון<input name="phone" type="tel" required autocomplete="tel"></label>
<label>במה נוכל לעזור?<textarea name="msg" rows="3"></textarea></label>
{'<button type="submit" data-via="wa" style="background:#16a34a;color:#fff">שליחה בוואטסאפ</button>' if wa else ''}
{'<button type="submit" data-via="mail" style="background:var(--c);color:#fff">שליחה במייל</button>' if c.get("email") else ''}
<p class="note">הפרטים נשלחים ישירות ל{E(c["name"])} מהטלפון או מהמייל שלכם, ואינם נשמרים באתר.</p></form></div></section></main>
<footer><div class="w">{E(c["name"])}{(" · " + E(c["area"])) if c.get("area") else ""} · <a href="tel:{E(tel)}">{E(tel)}</a>{(' · <a href="mailto:' + E(c["email"]) + '">' + E(c["email"]) + '</a>') if c.get("email") else ''}<br>
<a href="privacy.html">מדיניות פרטיות</a> · אתר: <a href="https://aut8digital.pages.dev" rel="nofollow">AUT8 Digital</a></div></footer>
{f'<a class="fab" href="https://wa.me/{wa}" rel="noopener" aria-label="וואטסאפ">וואטסאפ</a>' if wa else ''}
<script>document.getElementById('lead').addEventListener('submit',function(e){{e.preventDefault();var f=this,via=(e.submitter&&e.submitter.dataset.via)||'wa';
if(!f.reportValidity())return;var t='פנייה מהאתר – '+f.dataset.biz+'\\nשם: '+f.name.value+'\\nטלפון: '+f.phone.value+(f.msg.value?'\\nפרטים: '+f.msg.value:'');
var u=via==='mail'?'mailto:'+f.dataset.mail+'?subject='+encodeURIComponent('פנייה מהאתר')+'&body='+encodeURIComponent(t):'https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(t);
window.__lastLead=u;window.location.href=u;}});</script></body></html>'''
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
open(os.path.join(out, 'privacy.html'), 'w', encoding='utf-8').write(f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="{robots}"><title>מדיניות פרטיות – {E(c["name"])}</title></head>
<body style="font-family:system-ui,Arial;max-width:760px;margin:auto;padding:24px;line-height:1.8"><h1>מדיניות פרטיות</h1><p>האתר של {E(c["name"])} אינו אוסף או שומר מידע אישי. כשממלאים את טופס הפנייה, הפרטים נשלחים ישירות לעסק דרך וואטסאפ או המייל של הגולש, ואינם עוברים דרך שרתי האתר.</p><p>אין באתר עוגיות פרסום או מעקב. לשאלות: <a href="tel:{E(tel)}">{E(tel)}</a>.</p><p><a href="./">חזרה לאתר</a></p></body></html>''')
open(os.path.join(out, '_headers'), 'w').write('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n' + ('  X-Robots-Tag: noindex, nofollow\n' if c.get('test') else ''))
open(os.path.join(out, 'robots.txt'), 'w').write('User-agent: *\n' + ('Disallow: /\n' if c.get('test') else f'Allow: /\nSitemap: {url}sitemap.xml\n'))
if not c.get('test'): open(os.path.join(out, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{E(url)}</loc></url></urlset>')
print('built', out, 'images', len(imgs))
