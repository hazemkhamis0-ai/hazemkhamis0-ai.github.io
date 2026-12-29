#!/usr/bin/env python3
"""Generates the Arabic + English video pages and refreshes sitemap.xml.
Run from the repo root:  python3 build/build_videos.py"""
import json, os, html, datetime, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://hazemkhamis.online"
TODAY = datetime.date.today().isoformat()

FONTS_EN = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500'
            '&amp;family=Manrope:wght@400;600;700;800&amp;display=swap" rel="stylesheet">')
FONTS_AR = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700'
            '&amp;family=Manrope:wght@400;700;800&amp;display=swap" rel="stylesheet">')

T = {
 "en": {"dir":"ltr","lang":"en","home":"Home","videos":"Videos",
   "eyebrow":"PERFORMANCE MARKETING · VIDEO","h1":"Notes from","h1em":"the ad account.",
   "lede":"Short videos on paid media, tracking and the things that actually move a campaign — from live accounts across Egypt, Saudi Arabia and the Gulf.",
   "empty_t":"First videos are on the way","empty_p":"New episodes land here. In the meantime, the case studies on the homepage cover the same ground.",
   "back":"← Back to all videos","other":"اقرأ بالعربية","watch":"Watch","brand":"Hazem Khamis","sub":"Cairo · Egypt &amp; Gulf",
   "email":"Email Me","foot":"© Hazem Khamis — Performance Marketer, Cairo. Working across Egypt, Saudi Arabia &amp; the Gulf.",
   "title":"Videos — Hazem Khamis | Paid Media &amp; Tracking",
   "desc":"Short videos on paid media buying, conversion tracking and campaign strategy across Egypt, Saudi Arabia and the Gulf."},
 "ar": {"dir":"rtl","lang":"ar","home":"الرئيسية","videos":"الفيديوهات",
   "eyebrow":"الأداء التسويقي · فيديو","h1":"ملاحظات من","h1em":"داخل الحساب الإعلاني.",
   "lede":"فيديوهات قصيرة عن شراء الإعلانات والتتبّع والأشياء اللي بتفرق فعلاً في الحملة — من حسابات شغّالة في مصر والسعودية والخليج.",
   "empty_t":"أول الفيديوهات في الطريق","empty_p":"الحلقات الجديدة هتنزل هنا. لحد ما تنزل، دراسات الحالة في الصفحة الرئيسية بتغطي نفس المواضيع.",
   "back":"→ رجوع لكل الفيديوهات","other":"Read in English","watch":"شاهد","brand":"حازم خميس","sub":"القاهرة · مصر والخليج",
   "email":"راسلني","foot":"© حازم خميس — أداء تسويقي، القاهرة. أعمل في مصر والسعودية والخليج.",
   "title":"الفيديوهات — حازم خميس | إدارة حملات إعلانية وتتبّع",
   "desc":"فيديوهات قصيرة عن شراء الإعلانات المدفوعة وتتبّع التحويلات واستراتيجية الحملات في مصر والسعودية والخليج."},
}

def esc(s): return html.escape(str(s), quote=True)

def paths(lang, slug=None):
    base = "/videos" if lang == "en" else "/ar/videos"
    return base + ("/" + slug if slug else "") + "/"

def head(lang, title, desc, url, alt_url, image, extra_ld=""):
    t = T[lang]
    fonts = FONTS_EN if lang == "en" else FONTS_AR
    css = "/assets/theme.css"
    noindex = '<meta name="robots" content="noindex, follow" />' if NOINDEX else \
              '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />'
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}" dir="{t['dir']}">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title}</title>
<meta name="description" content="{desc}" />
{noindex}
<meta name="theme-color" content="#0B0B0E" />
<link rel="canonical" href="{SITE}{url}" />
<link rel="alternate" hreflang="en" href="{SITE}{alt_url if lang=='ar' else url}" />
<link rel="alternate" hreflang="ar" href="{SITE}{url if lang=='ar' else alt_url}" />
<link rel="alternate" hreflang="x-default" href="{SITE}{url if lang=='en' else alt_url}" />
<meta property="og:type" content="website" />
<meta property="og:url" content="{SITE}{url}" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:image" content="{image}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="{image}" />
<link rel="icon" href="/favicon.ico" sizes="any" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
{fonts}
<link rel="stylesheet" href="{css}" />
{extra_ld}
</head>
<body dir="{t['dir']}">
<div class="bg-glow" aria-hidden="true"></div>
<div class="wrap">
  <header class="topbar">
    <a class="mark" href="{'/' if lang=='en' else '/'}" aria-label="{t['brand']}">
      <span class="mark-text"><strong>{t['brand']}</strong><span>{t['sub']}</span></span>
    </a>
    <nav class="top-links" aria-label="{t['videos']}">
      <a href="/">{t['home']}</a>
      <a href="{paths(lang)}">{t['videos']}</a>
      <a class="lang" href="{alt_url}" hreflang="{'ar' if lang=='en' else 'en'}">{'العربية' if lang=='en' else 'English'}</a>
      <a class="gold" href="mailto:hazem.khamis0@gmail.com">{t['email']}</a>
    </nav>
  </header>
'''

def foot(lang):
    t = T[lang]
    return f'''  <footer>
    <span>{t['foot']}</span>
    <span><a href="/">{t['home']} ↑</a></span>
  </footer>
</div>
<a class="wa-float" href="https://wa.me/201149049805" target="_blank" rel="noopener" aria-label="WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg></a>
</body>
</html>
'''

def write(relpath, content):
    p = ROOT / relpath.strip("/")
    p.mkdir(parents=True, exist_ok=True)
    (p / "index.html").write_text(content, encoding="utf-8")
    return relpath

def thumb(v): return f"https://i.ytimg.com/vi/{v['youtube']}/maxresdefault.jpg"

def index_page(lang, videos):
    t = T[lang]
    url, alt = paths(lang), paths("ar" if lang == "en" else "en")
    image = f"{SITE}/assets/og-image-v3.jpg"
    if videos:
        items = ",".join(
            f'{{"@type":"ListItem","position":{i+1},"url":"{SITE}{paths(lang, v["slug"])}"}}'
            for i, v in enumerate(videos))
        ld = ('<script type="application/ld+json">'
              f'{{"@context":"https://schema.org","@type":"ItemList","itemListElement":[{items}]}}'
              '</script>')
        cards = "\n".join(f'''      <a class="vcard" href="{paths(lang, v['slug'])}">
        <div class="vthumb"><img src="{thumb(v)}" width="1280" height="720" loading="lazy"
             alt="{esc(v[lang]['title'])}" /><span class="vplay" aria-hidden="true">▶</span></div>
        <div class="vbody">
          <span class="vdate">{v['date']}</span>
          <h2>{esc(v[lang]['title'])}</h2>
          <p>{esc(v[lang]['description'])}</p>
          <div class="vtags">{"".join(f'<span class="vtag">{esc(x)}</span>' for x in v.get('tags',[]))}</div>
        </div>
      </a>''' for v in videos)
        body = f'    <div class="vgrid">\n{cards}\n    </div>'
    else:
        ld = ""
        body = (f'    <div class="empty"><strong>{t["empty_t"]}</strong>'
                f'<span>{t["empty_p"]}</span></div>')
    return head(lang, t["title"], t["desc"], url, alt, image, ld) + f'''
  <section class="page-head">
    <p class="eyebrow"><i></i>{t['eyebrow']}</p>
    <h1>{t['h1']} <em>{t['h1em']}</em></h1>
    <p class="lede">{t['lede']}</p>
    <p class="lang-switch"><a href="{alt}">{t['other']}</a></p>
  </section>
{body}
''' + foot(lang)

def video_page(lang, v):
    t = T[lang]
    url, alt = paths(lang, v["slug"]), paths("ar" if lang == "en" else "en", v["slug"])
    d = v[lang]
    title = f"{esc(d['title'])} — {t['brand']}"
    ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "VideoObject",
        "name": d["title"], "description": d["description"],
        "thumbnailUrl": [thumb(v)], "uploadDate": v["date"],
        "duration": v.get("duration", "PT5M"),
        "embedUrl": f"https://www.youtube.com/embed/{v['youtube']}",
        "contentUrl": f"https://www.youtube.com/watch?v={v['youtube']}",
        "inLanguage": t["lang"],
        "publisher": {"@type": "Person", "name": "Hazem Khamis", "url": SITE + "/"},
    }, ensure_ascii=False) + '</script>\n<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["home"], "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": t["videos"], "item": SITE + paths(lang)},
            {"@type": "ListItem", "position": 3, "name": d["title"]}]
    }, ensure_ascii=False) + '</script>')
    paras = "\n".join(f"    <p>{esc(p.strip())}</p>"
                      for p in d.get("body", "").split("\n") if p.strip())
    return head(lang, title, esc(d["description"]), url, alt, thumb(v), ld) + f'''
  <nav class="crumbs" aria-label="breadcrumb">
    <a href="/">{t['home']}</a> · <a href="{paths(lang)}">{t['videos']}</a>
  </nav>
  <section class="page-head">
    <p class="eyebrow"><i></i>{v['date']}</p>
    <h1>{esc(d['title'])}</h1>
    <p class="lede">{esc(d['description'])}</p>
    <p class="lang-switch"><a href="{alt}">{t['other']}</a></p>
  </section>
  <div class="player">
    <iframe src="https://www.youtube-nocookie.com/embed/{v['youtube']}"
      title="{esc(d['title'])}" loading="lazy" allowfullscreen
      allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture"></iframe>
  </div>
  <article class="article">
{paras}
  </article>
  <a class="backlink" href="{paths(lang)}">{t['back']}</a>
''' + foot(lang)

data = json.loads((ROOT / "videos.json").read_text(encoding="utf-8"))
videos = sorted(data.get("videos", []), key=lambda v: v["date"], reverse=True)
NOINDEX = not videos

written = []
for lang in ("en", "ar"):
    written.append(write(paths(lang), index_page(lang, videos)))
    for v in videos:
        written.append(write(paths(lang, v["slug"]), video_page(lang, v)))

# sitemap
urls = [(SITE + "/", TODAY, "1.0"), (SITE + "/ar/", TODAY, "0.9")]
if videos:
    for lang in ("en", "ar"):
        urls.append((SITE + paths(lang), TODAY, "0.8"))
        for v in videos:
            urls.append((SITE + paths(lang, v["slug"]), v["date"], "0.7"))
body = "\n".join(
    f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{m}</lastmod>\n"
    f"    <changefreq>monthly</changefreq>\n    <priority>{p}</priority>\n  </url>"
    for u, m, p in urls)
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n",
    encoding="utf-8")

print(f"videos: {len(videos)} | pages: {len(written)} | noindex: {NOINDEX}")
for w in written: print("  ", w)
print("sitemap urls:", len(urls))

# the full sitemap belongs to build_pages.py
import subprocess, sys
subprocess.run([sys.executable, str(ROOT / "build" / "build_pages.py")], check=True)
