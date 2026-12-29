#!/usr/bin/env python3
"""Builds the whole site except /videos/.  Run:  python3 build/build_pages.py
Source: build/home.src (English, holds every industry and client card).
  -> index.html, ar/index.html           homepages, chips link to the pages below
  -> work/<slug>/, ar/work/<slug>/       one page per industry
  -> services/<slug>/, ar/services/...   service pages
  -> assets/site.css, assets/site-ar.css, sitemap.xml"""
import re, json, pathlib, subprocess, sys, datetime, hashlib, html
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://hazemkhamis.online"
subprocess.run([sys.executable, str(ROOT/"build"/"build_ar_home.py")], check=True)
SRC = {"en": (ROOT/"build"/"home.src").read_text(encoding="utf-8"), "ar": (ROOT/"build"/".ar_full.html").read_text(encoding="utf-8")}

# key: slug, (en h1, en title, en description), (ar ...)
IND = {
"ecom": ("ecommerce", ("E-commerce ads in Saudi Arabia and Egypt","E-commerce Ads in Saudi Arabia & Egypt","Online stores on TikTok and Meta: Kleen Gaming at 5.01x return, Shapers from 80 to 300 orders a month, with the ad account results."),
  ("إعلانات المتاجر الإلكترونية في السعودية ومصر","إعلانات المتاجر الإلكترونية في السعودية ومصر","متاجر إلكترونية على تيك توك وميتا: عائد 5.01x مع Kleen Gaming، ومن 80 إلى 300 طلب شهريًا مع Shapers، مع نتائج الحسابات الإعلانية.")),
"fnb": ("restaurants", ("Restaurant and food ads","Restaurant & Food Ads","Paid ads for restaurants, cafés and patisseries: 10M impressions and 13,911 sign-ups for Hekaya El Shawaya, 7M+ TikTok views for Étoile."),
  ("إعلانات المطاعم والأغذية","إعلانات المطاعم والأغذية","إعلانات مدفوعة للمطاعم والمقاهي ومحلات الحلويات: 10 ملايين ظهور و13,911 تسجيلًا لحكاية الشواية، وأكثر من 7 ملايين مشاهدة على تيك توك لـ Étoile.")),
"realestate": ("real-estate", ("Real estate ads in Egypt and Saudi Arabia","Real Estate Ads in Egypt & Saudi Arabia","Lead campaigns for developers, a seaside resort and a valuation firm: 27 EGP per qualified lead for El Doha, 223 leads for new launches."),
  ("إعلانات العقارات في مصر والسعودية","إعلانات العقارات في مصر والسعودية","حملات عملاء محتملين لمطورين عقاريين ومنتجع ساحلي وشركة تقييم: 27 جنيهًا للعميل المؤهل مع الدوحة، و223 عميلًا محتملًا لمشاريع جديدة.")),
"clinic": ("clinics", ("Ads for clinics and medical brands","Ads for Clinics & Medical Brands","Campaigns for physical therapy, orthopedics and dental: 11.7M impressions for Straumann and 883,149 for Dr. Amr Elders, with the results tables."),
  ("إعلانات العيادات والعلامات الطبية","إعلانات العيادات والعلامات الطبية","حملات للعلاج الطبيعي والعظام والأسنان: 11.7 مليون ظهور لـ Straumann و883,149 ظهورًا للدكتور عمرو الدرس، مع جداول النتائج.")),
"edu": ("education", ("Ads for online tutoring","Ads for Online Education & Tutoring","A media plan and campaign report for Manhaj, online tutoring in Saudi Arabia: 144 enquiries, 58 qualified leads and 30 trial lessons booked."),
  ("إعلانات التعليم عن بُعد","إعلانات التعليم والدروس عن بُعد","خطة إعلانية وتقرير حملة لمنهج، دروس عن بُعد في السعودية: 144 استفسارًا و58 عميلًا مؤهلًا و30 حصة تجريبية محجوزة.")),
"equip": ("equipment", ("Ads for equipment brands in Egypt","Ads for Equipment Brands in Egypt","Message and follower campaigns for power equipment: 6 EGP per conversation for BRAVA Power, 0.47 EGP per follower for Honda Power Products."),
  ("إعلانات الأجهزة والمعدات في مصر","إعلانات الأجهزة والمعدات في مصر","حملات رسائل ومتابعين لمعدات الطاقة: 6 جنيهات للمحادثة مع BRAVA Power، و0.47 جنيه للمتابع مع Honda Power Products.")),
"interior": ("interior-design", ("Ads for interior design and kitchens","Ads for Interior Design & Kitchens","Lead campaigns for kitchens, design and finishing: 91 leads and 77 calls for Kitchen Line, 37.06 EGP per lead for Maqam."),
  ("إعلانات التصميم الداخلي والمطابخ","إعلانات التصميم الداخلي والمطابخ","حملات عملاء محتملين للمطابخ والتصميم والتشطيب: 91 عميلًا محتملًا و77 مكالمة لكيتشن لاين، و37.06 جنيهًا للعميل المحتمل مع Maqam.")),
"events": ("events", ("Ads for weddings and events","Ads for Weddings & Events","Message campaigns for wedding planners, a DJ and a live band: 4,343 conversations from one ad at 3.52 EGP each for Le Mariage Orabi."),
  ("إعلانات الأفراح والمناسبات","إعلانات الأفراح والمناسبات","حملات رسائل لمنظمي الأفراح ودي جي وفرقة موسيقية: 4,343 محادثة من إعلان واحد بتكلفة 3.52 جنيه للمحادثة مع Le Mariage Orabi.")),
"travel": ("travel", ("Ads for travel and adventure trips","Ads for Travel & Adventure Trips","The paid media plan for Camino, adventure trips in Saudi Arabia: four ad groups, 267 SAR a day and 70% of the budget on TikTok."),
  ("إعلانات السفر والرحلات","إعلانات السفر ورحلات المغامرات","الخطة الإعلانية لكامينو، رحلات مغامرات في السعودية: أربع مجموعات إعلانية و267 ريالًا يوميًا و70% من الميزانية على تيك توك.")),
"b2b": ("b2b", ("Lead generation ads for B2B services","B2B Lead Generation Ads","Lead campaigns for companies whose sale starts with a form: 158 leads for ABC Egypt, from $1.21 per lead, and the plan for Wasla Talent."),
  ("إعلانات العملاء المحتملين لخدمات الشركات","إعلانات العملاء المحتملين لخدمات الشركات","حملات لشركات تبدأ مبيعاتها بنموذج بيانات: 158 عميلًا محتملًا لـ ABC Egypt بأقل تكلفة 1.21 دولار، وخطة وصلة للتوظيف.")),
"agency": ("agencies", ("Ads that bring clients to agencies","Client Acquisition Ads for Agencies","Campaigns that bring business owners to the agency itself: 134 conversations for Tafasil at 50.28 SAR each, and the plan for Primez Media."),
  ("إعلانات تجلب العملاء للوكالات","إعلانات جلب العملاء للوكالات","حملات تجلب أصحاب الأنشطة إلى الوكالة نفسها: 134 محادثة لتفاصيل بتكلفة 50.28 ريالًا للمحادثة، وخطة Primez Media.")),
}
# slug: service number on the homepage, texts, included list, cases (part of the heading or logo path)
SRV = {
"media-buying": (0, ("Paid media buying in Saudi Arabia, the UAE and Egypt","Media Buyer for Saudi Arabia, UAE & Egypt","Paid media strategy and buying on Meta, TikTok, Google and Snapchat for brands in Saudi Arabia, the UAE and Egypt, with real account results."),
  ("شراء الإعلانات المدفوعة في السعودية والإمارات ومصر","ميديا باير للسعودية والإمارات ومصر","استراتيجية الإعلانات المدفوعة وشراؤها على ميتا وتيك توك وجوجل وسناب شات لعلامات في السعودية والإمارات ومصر، مع نتائج حقيقية من الحسابات."),
  ("What each platform does",[("Meta","Messages, calls and lead forms for clinics, restaurants, interiors and events."),("TikTok","Native video for stores and food brands, such as Kleen Gaming and Étoile."),("Google","Search campaigns for people already looking, as with Aain Valuation."),("Snapchat","Part of the plan for A&amp;B Sportswear in Saudi Arabia.")]),
  ("دور كل منصة",[("ميتا","رسائل ومكالمات ونماذج عملاء للعيادات والمطاعم والتصميم الداخلي والمناسبات."),("تيك توك","فيديو بأسلوب المنصة للمتاجر والأغذية، مثل Kleen Gaming وÉtoile."),("جوجل","حملات بحث لمن يبحث عن الخدمة بالفعل، كما مع عائن للتقييم."),("سناب شات","جزء من خطة A&amp;B Sportswear في السعودية.")]),
  ["04-kleen","02-toile","aain","eldoha"]),
"tracking": (1, ("Conversion tracking: Pixel, CAPI, GTM and GA4","Conversion Tracking Setup: CAPI, GTM & GA4","Pixel and Conversions API setup, Google Tag Manager, data layer and GA4, so ad platform numbers and real sales can be compared."),
  ("تتبّع التحويلات: البكسل وCAPI وGTM وGA4","إعداد تتبّع التحويلات: CAPI وGTM وGA4","إعداد البكسل وواجهة التحويلات وGoogle Tag Manager وطبقة البيانات وGA4، لتصبح أرقام المنصات قابلة للمقارنة بالمبيعات الفعلية."),
  ("What gets set up",[("Pixel and Conversions API","The same event is sent from the browser and from the server, so fewer conversions go missing."),("Google Tag Manager","All the tags sit in one container, so changes are tested before they go live."),("Data layer","The site passes the order value, currency and product to the tags."),("GA4","A second reading of traffic and sales, next to what each ad platform reports.")]),
  ("ما الذي يتم إعداده",[("البكسل وواجهة التحويلات","يُرسل الحدث نفسه من المتصفح ومن الخادم، فيقل عدد التحويلات المفقودة."),("Google Tag Manager","تجتمع كل الأكواد في حاوية واحدة، فتُختبر التغييرات قبل نشرها."),("طبقة البيانات","يمرر الموقع قيمة الطلب والعملة والمنتج إلى الأكواد."),("GA4","قراءة ثانية للزيارات والمبيعات بجانب ما تعلنه كل منصة إعلانية.")]),
  ["04-kleen","manhaj"]),
}
UI = {"en": dict(p="", home="Home", work="Results", services="Services", more="More about this service", results="Results from this work", other="Other industries", all="All results",
        cta="Working on something similar?", ctap="Send me the account, the product, or just the problem. I'll reply with an honest read on what I'd do first.", wa="Message me on WhatsApp", brief="Fill in the short brief", nav="Industries", crumb="Breadcrumb"),
      "ar": dict(p="/ar", home="الرئيسية", work="النتائج", services="الخدمات", more="المزيد عن هذه الخدمة", results="نتائج من هذا العمل", other="قطاعات أخرى", all="كل النتائج",
        cta="هل تعمل على مشروع مشابه؟", ctap="أرسل لي الحساب أو المنتج أو المشكلة نفسها، وسأرد برأي صريح فيما سأبدأ به.", wa="راسلني على واتساب", brief="املأ النموذج القصير", nav="القطاعات", crumb="مسار التنقل")}
NAME = {"en":"Hazem Khamis","ar":"حازم خميس"}

def one(p, s, fl=re.S):
    m = re.search(p, s, fl); assert m, p; return m
def chips(h, L, cur):
    """filter buttons -> links to the pages"""
    pre = UI[L]["p"]
    def f(m):
        k, t = m[1], m[2]
        u = f"{pre}/#work" if k == "all" else f"{pre}/work/{IND[k][0]}/"
        return f'<a href="{u}"' + (' aria-current="page"' if k == cur else '') + f'>{t}</a>'
    h = re.sub(r'<button type="button" data-f="(\w+)" aria-pressed="\w+">(.*?)</button>', f, h)
    h = h.replace('<div class="chip-set" role="group"', '<nav class="chip-set"')
    return re.sub(r'(<nav class="chip-set".*?)</div>', r'\1</nav>', h, count=1, flags=re.S)

CSSX = '''
  /* links between pages */
  .service-more{display:inline-flex; align-items:center; min-height:34px; margin-top:6px; color:var(--gold2); font-size:14px; font-weight:700}
  .crumbs{margin:22px 0 14px; font-size:13px; color:var(--muted)}
  .crumbs a{color:var(--muted); display:inline-block; padding:6px 0}
  .crumbs i{font-style:normal; margin:0 8px; opacity:.6}
  .page-in h1{font-family:"Playfair Display",serif; font-size:clamp(30px,4.4vw,46px); line-height:1.12; margin:0; font-weight:600; max-width:none; letter-spacing:-.01em}
  .page-in .case h2{font-family:inherit; margin:0; font-size:20px; line-height:1.2; font-weight:800; letter-spacing:-.01em}
  .page-in .ind h2{font-family:inherit; margin:26px 0 6px; font-size:16px; line-height:1.4; font-weight:800; color:var(--gold2); letter-spacing:0}
  .page-in .ind-band{min-height:150px}
  .page-in .case{opacity:1; transform:none}
  .page-in .sub{font-size:clamp(24px,3vw,32px); margin:36px 0 16px}
  .incl{margin:0; display:grid; grid-template-columns:repeat(2,1fr); gap:0 36px}
  .incl div{padding:12px 0; border-top:1px solid var(--line-soft)}
  .incl dt{font-weight:800; font-size:15px}
  .incl dd{margin:4px 0 0; color:#CFC9BC; font-size:15px}
  .page-cta{margin-top:36px}
  .page-cta .btns{display:flex; flex-wrap:wrap; gap:10px; margin-top:20px}
  .page-cta h2{font-size:clamp(26px,3.6vw,38px)}
  @media (max-width:760px){ .incl{grid-template-columns:1fr} .page-in .ind-band{min-height:0} }
'''
def css(h):
    h = h.replace('.fbar button[aria-pressed="true"]', '.fbar a[aria-current="page"]').replace('.fbar button', '.fbar a')
    h = h.replace('.fbar a{font:inherit;', '.fbar a{text-decoration:none; display:inline-flex; align-items:center; font:inherit;', 1)
    return h.replace('</style>', CSSX + '</style>', 1)

PAGE_JS = '''(function(){
  var lb = document.getElementById('lb'), im = lb.querySelector('img'), set = [], at = 0;
  var pv = document.getElementById('lbPrev'), nx = document.getElementById('lbNext');
  function show(i){ at = (i + set.length) % set.length; im.src = set[at]; pv.hidden = nx.hidden = set.length < 2; }
  document.querySelectorAll('[data-set]').forEach(function(b){ b.addEventListener('click', function(){ set = b.dataset.set.split(' '); im.alt = b.dataset.alt; show(0); lb.showModal(); }); });
  pv.addEventListener('click', function(){ show(at - 1); });
  nx.addEventListener('click', function(){ show(at + 1); });
  document.getElementById('lbClose').addEventListener('click', function(){ lb.close(); });
  lb.addEventListener('click', function(e){ if (e.target === lb) lb.close(); });
  lb.addEventListener('keydown', function(e){
    if (set.length < 2 || (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft')) return;
    show(at + ((e.key === 'ArrowRight') !== (document.documentElement.dir === 'rtl') ? 1 : -1));
  });
  var c = document.querySelector('.fbar [aria-current]'), f = document.querySelector('.fbar');
  if (c) { var a = c.getBoundingClientRect(), r = f.getBoundingClientRect(); f.scrollLeft += a.left - r.left - (r.width - a.width) / 2; }
})();
'''
(ROOT/"assets"/"page.js").write_text(PAGE_JS, encoding="utf-8")
ver = lambda s: hashlib.md5(s.encode()).hexdigest()[:8]
urls = []

def write(path, s):
    f = ROOT/path.strip("/")/"index.html"; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(s, encoding="utf-8")

for L in ("en", "ar"):
    h = css(SRC[L]); u = UI[L]; pre = u["p"]
    style = one(r'<style>(.*?)</style>', h)[1]
    cssname = "site.css" if L == "en" else "site-ar.css"
    (ROOT/"assets"/cssname).write_text(style, encoding="utf-8")
    inds = {m[1]: m[0] for m in re.finditer(r'<article class="ind" data-i="(\w+)".*?</article>', h, re.S)}
    cases = re.findall(r'<article class="case [^>]*data-i="\w+"[^>]*>.*?</article>', h, re.S)
    assert set(inds) == set(IND)
    proof = dict((m[2], m[1]) for m in re.finditer(r'<img src="(/?assets/proof-([\w-]+)\.webp[^"]*)"', h))
    plan = {}
    for m in re.finditer(r'data-full="(/assets/plan-([\w-]+?)-\d+\.webp[^"]*)"', h): plan.setdefault(m[2], []).append(m[1])

    # ---------- homepage ----------
    o = chips(h, L, "")
    o = re.sub(r'\s*<article class="ind".*?</article>', '', o, flags=re.S)
    o = re.sub(r'\s*<article class="case client".*?</article>', '', o, flags=re.S)
    a, b = o.index("  /* industry filter */"), o.index("  /* image viewer")
    o = o[:a] + """  var ps = document.querySelectorAll('.proof'), pl = document.querySelectorAll('.plan');
  var pfWrap = document.querySelector('.proofs'), pfMore = document.getElementById('moreProofs');
  pfMore.addEventListener('click', function(){ pfWrap.classList.remove('short'); pfMore.hidden = true; });

""" + o[b:]
    parts = re.split(r'(<div class="service-no">)', o)
    for slug, v in SRV.items():
        i = 2 + v[0]*2
        parts[i] = re.sub(r'</p>', f'<br /><a class="service-more" href="{pre}/services/{slug}/">{u["more"]}</a></p>', parts[i], count=1)
    o = "".join(parts)
    (ROOT/("index.html" if L == "en" else "ar/index.html")).write_text(o, encoding="utf-8")
    urls.append((pre + "/", "1.0" if L == "en" else "0.9"))

    # ---------- shared parts of the inner pages ----------
    top = one(r'<header class="topbar">.*?</header>', h)[0].replace('href="#top"', f'href="{pre}/"').replace('href="#', f'href="{pre}/#')
    fbar = one(r'<div class="fbar">.*?</div>\s*</div>', h)[0]
    lbx = one(r'<dialog class="lb".*?</dialog>', h)[0]
    foot = one(r'<footer>.*?</footer>', h)[0].replace('href="#top"', 'href="#top"')
    waf = one(r'<a class="wa-float".*?</a>', h)[0]
    wal = html.escape(html.unescape(one(r'<a class="wa-float" href="([^"]+)"', h)[1]))
    fonts = "\n".join(re.findall(r'<link (?:rel="preconnect"|rel="preload" as="style"|href="https://fonts)[^>]*>', h))
    steps = one(r'<ol class="steps">.*?</ol>', h)[0]
    services = re.findall(r'<div class="service">.*?<h3>(.*?)</h3>\s*<p>(.*?)</p>', h, re.S)

    def card(c):
        c = re.sub(r' hidden>', '>', c, count=1).replace(' rv"', ' in"').replace('<h3>', '<h2>').replace('</h3>', '</h2>')
        nm = re.sub(r'<[^>]+>', '', one(r'<h2>(.*?)</h2>', c)[1]).strip()
        c = re.sub(r'data-proof="([\w-]+)"', lambda m: f'data-set="/{proof[m[1]].lstrip("/")}" data-alt="{nm}"', c)
        c = re.sub(r'data-plan="([\w-]+)"', lambda m: f'data-set="{" ".join(plan[m[1]])}" data-alt="{nm}"', c)
        return c
    def page(path, key, txt, crumb, body, ld):
        h1, title, desc = txt; url = SITE + pre + path
        other = "ar" if L == "en" else "en"
        t = re.sub(r'(<a class="lang" href=")[^"]*"', rf'\g<1>{UI[other]["p"]}{path}"', top)
        ti, de = html.escape(f"{title} | {NAME[L]}"), html.escape(desc)
        assert len(ti) < 85 and len(de) < 190, (ti, len(de))
        bc = {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":u["home"],"item":SITE+pre+"/"},{"@type":"ListItem","position":2,"name":crumb,"item":url}]}
        g = json.dumps({"@context":"https://schema.org","@graph":[dict(ld, url=url, name=h1, description=desc, inLanguage=L) if ld["@type"]=="CollectionPage" else dict(ld, url=url, name=h1, description=desc), bc]}, ensure_ascii=False)
        s = f'''<!doctype html>
<html lang="{L}"{' dir="rtl"' if L == "ar" else ''}>
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="color-scheme" content="dark" />
<title>{ti}</title>
<meta name="description" content="{de}" />
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />
<meta name="author" content="Hazem Khamis" />
<meta name="theme-color" content="#0B0B0E" />
<link rel="canonical" href="{url}" />
<link rel="alternate" hreflang="en" href="{SITE}{path}" />
<link rel="alternate" hreflang="ar" href="{SITE}/ar{path}" />
<link rel="alternate" hreflang="x-default" href="{SITE}{path}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Hazem Khamis" />
<meta property="og:locale" content="{'en_US' if L == 'en' else 'ar_EG'}" />
<meta property="og:url" content="{url}" />
<meta property="og:title" content="{ti}" />
<meta property="og:description" content="{de}" />
<meta property="og:image" content="{SITE}/assets/og-image-v3.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="/favicon.ico" sizes="any" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<script type="application/ld+json">{g}</script>
{fonts}
<link rel="stylesheet" href="/assets/{cssname}?v={ver(style)}" />
</head>
<body>
<div class="bg-glow" aria-hidden="true"></div>
<div class="wrap" id="top">
  <div class="stick">
  {t}
  {chips(fbar, L, key)}
  <main class="page-in">
    <nav class="crumbs" aria-label="{u['crumb']}"><a href="{pre}/">{u['home']}</a><i>/</i><span aria-current="page">{crumb}</span></nav>
{body}
    <div class="contact page-cta">
      <h2>{u['cta']}</h2>
      <p>{u['ctap']}</p>
      <div class="btns"><a class="btn btn-primary" href="{wal}" target="_blank" rel="noopener">{u['wa']}</a><a class="btn btn-ghost" href="{pre}/#contact">{u['brief']}</a></div>
    </div>
    {lbx}
    {foot}
  </main>
</div>
{waf}
<script src="/assets/page.js?v={ver(PAGE_JS)}" defer></script>
</body>
</html>
'''
        s = re.sub(r'(src|href)="assets/', r'\1="/assets/', s)
        write(pre + path, s); urls.append((pre + path, "0.8" if L == "en" else "0.7"))

    TI = 1 if L == "en" else 2
    who = {"@type":"Person","name":"Hazem Khamis","url":SITE+"/"}
    for k, v in IND.items():
        art = inds[k].replace(' hidden>', '>', 1)
        crumb = one(r'<h3>(.*?)</h3>', art)[1]
        art = re.sub(r'<h3>.*?</h3>', lambda m: f'<h1>{html.escape(v[TI][0])}</h1>', art, count=1).replace('<h4>', '<h2>').replace('</h4>', '</h2>')
        mine = [card(c) for c in cases if f'data-i="{k}"' in c.split('>')[0]]
        mine.sort(key=lambda c: 'stage solo' in c)
        body = art + '\n<div class="cases ind-view">\n' + "\n".join(mine) + '\n</div>'
        page(f"/work/{v[0]}/", k, v[TI], crumb, body, {"@type":"CollectionPage","author":who})
    for slug, v in SRV.items():
        head, items = v[2+TI]
        nm, lead = services[v[0]]; nm = re.sub(r'\s*<span>.*', '', nm, flags=re.S)
        inc = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in items)
        sel = [card(next(c for c in cases if x in c)) for x in v[5]]
        st = steps.replace('<h3>', '<h3>')
        body = f'''<article class="ind"><div class="ind-body"><h1>{html.escape(v[TI][0])}</h1><p class="ind-lead">{lead}</p><h2>{head}</h2><dl class="incl">{inc}</dl></div></article>
<h2 class="sub">{one(r'<section id="process">.*?<p class="sec-label">(.*?)</p>', h)[1]}</h2>
{st}
<h2 class="sub">{u['results']}</h2>
<div class="cases ind-view">
{chr(10).join(sel)}
</div>'''
        page(f"/services/{slug}/", "", v[TI], nm, body, {"@type":"Service","provider":who,"areaServed":["Saudi Arabia","United Arab Emirates","Egypt"]})

d = datetime.date.today().isoformat()
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  "".join(f'  <url><loc>{SITE}{p}</loc><lastmod>{d}</lastmod><priority>{r}</priority></url>\n' for p, r in urls) + '</urlset>\n', encoding="utf-8")
print(len(urls), "pages")

# ---------- Google Tag Manager on every page ----------
GTM = "GTM-WXTT6727"
HEAD = """<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','%s');</script>
<!-- End Google Tag Manager -->""" % GTM
BODY = """<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=%s"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->""" % GTM
TRACK = (ROOT/"assets"/"track.js").read_text(encoding="utf-8")
n = 0
for f in ROOT.rglob("index.html"):
    s = f.read_text(encoding="utf-8")
    if GTM not in s:
        rel = f.relative_to(ROOT).as_posix(); lang = "ar" if rel.startswith("ar/") else "en"; rel = rel.removeprefix("ar/")
        ind = next((v[0] for v in IND.values() if rel == f"work/{v[0]}/index.html"), "none")
        kind = {"index.html":"home"}.get(rel) or {"work":"industry","services":"service","videos":"videos"}[rel.split("/")[0]]
        ctx = f"""<!-- Data layer: page details, read by GTM -->
<script>window.siteContext={{page_type:'{kind}',industry:'{ind}',site_language:'{lang}'}};
window.dataLayer=window.dataLayer||[];dataLayer.push(siteContext);</script>
"""
        s = s.replace("</body>", f'<script src="/assets/track.js?v={ver(TRACK)}" defer></script>\n</body>', 1)
        s, a = re.subn(r'(<meta charset="utf-8" />)', lambda m: m[1] + "\n" + ctx + HEAD, s, count=1)
        s, b = re.subn(r'(<body[^>]*>)', lambda m: m[1] + "\n" + BODY, s, count=1)
        assert a and b, f
        f.write_text(s, encoding="utf-8")
    n += 1
print("GTM on", n, "pages")
