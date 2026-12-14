# Hazem Khamis — Portfolio Landing Page

نسخة الصفحة بعد تحسين الـ SEO والسرعة. جاهزة للرفع على GitHub Pages.

## الملفات
```
index.html            الصفحة (62 KB بدل 1.8 MB)
assets/               45 صورة webp + og-image.jpg
favicon.ico           أيقونة التاب
apple-touch-icon.png  أيقونة الآيفون
robots.txt            يسمح لجوجل بالفهرسة
sitemap.xml           خريطة الموقع
.nojekyll             مهم — من غيره GitHub بيتجاهل بعض الملفات
```

## خطوات الرفع

1. على GitHub اعمل repo جديد باسم **`hazemkhamis0-ai.github.io`** بالظبط كده، Public.
2. افتح الريبو → **Add file → Upload files** → اسحب كل الملفات **وفولدر assets** جواه.
   (لو بتستخدم الموبايل: نزّل الـ zip على اللاب الأول — الرفع محتاج سحب فولدر.)
3. Commit.
4. **Settings → Pages** → Source: `Deploy from a branch` → Branch: `main` / root → Save.
5. استنى 1–2 دقيقة → الصفحة تبقى على `https://hazemkhamis0-ai.github.io/`

## لو هتستخدم دومين تاني

اللينك مكتوب في **6 مكان** في `index.html` + مرة في `robots.txt` + مرة في `sitemap.xml`.
اعمل Find & Replace لـ `https://hazemkhamis0-ai.github.io` باللينك الجديد (من غير `/` في الآخر).

ولو دومين خاص (مثلاً hazemkhamis.com):
- ضيف ملف اسمه `CNAME` جوه الريبو محتواه سطر واحد: `hazemkhamis.com`
- عند مزوّد الدومين: A records لـ `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
- و CNAME للـ `www` يشاور على `hazemkhamis0-ai.github.io`
- في Settings → Pages فعّل **Enforce HTTPS**

## بعد الرفع — خطوات الـ SEO

1. **Google Search Console** → Add property → URL prefix → اللينك
   - التحقق عن طريق HTML tag: هيديك ميتا تاج، حطه في `<head>` جنب الميتاهات التانية
   - Sitemaps → ضيف `sitemap.xml`
   - URL Inspection → اللينك → **Request Indexing**
2. **Bing Webmaster Tools** → import من Search Console (دقيقة واحدة)
3. جرّب شكل اللينك لما يتشير:
   - Facebook/WhatsApp: developers.facebook.com/tools/debug
   - LinkedIn: linkedin.com/post-inspector
   - لو الصورة القديمة ظهرت اضغط Scrape Again
4. حط اللينك في: LinkedIn (Website + Featured)، توقيع الإيميل، الـ CV، البايو بتاع إنستجرام

## اللي اتعمل في النسخة دي

- 63 صورة base64 اتحوّلت لـ 45 ملف webp منفصل → الصفحة من 1.8 MB لـ 62 KB
- `width` و `height` على كل صورة → مفيش نطنطة وقت التحميل (CLS)
- Open Graph + Twitter Card + صورة شير 1200×630
- `canonical` + `robots` meta + sitemap + robots.txt
- JSON-LD `Person` schema (اسم، مهنة، سكيلز، لينكدإن، تليفون، إيميل)
- فافيكون حقيقي بدل الفاضي
- 40 عنوان `<h3>` لأسامي البراندات بقوا `div` → هيكل العناوين بقى منطقي لجوجل

## اختياري بعدين

- تنزيل خطوط Playfair و Manrope لوكال بدل Google Fonts (يوفر ~200ms)
- نسخة عربية على `/ar/` مع `hreflang` — مفيدة للسوق الخليجي
