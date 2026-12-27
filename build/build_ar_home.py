#!/usr/bin/env python3
"""Generates /ar/index.html — the Arabic (RTL) version of the homepage."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://hazemkhamis.online"
h = (ROOT / "index.html").read_text(encoding="utf-8")

# ---------- 1. text ----------
TR = [
('<small>Restaurant, Saudi Arabia</small><b>Hekaya El Shawaya</b><strong>10M paid impressions</strong><span>13,911 sign-ups at 4.72 SAR each</span>', '<small>مطعم، السعودية</small><b>حكاية الشواية</b><strong>10 ملايين ظهور مدفوع</strong><span>13,911 تسجيلًا بتكلفة 4.72 ريال للتسجيل</span>'),
('Enlarge screenshot: Hekaya El Shawaya', 'تكبير الصورة: حكاية الشواية'),
('Ads manager results: Hekaya El Shawaya', 'نتائج مدير الإعلانات: حكاية الشواية'),
('<small>Google Ads, Saudi Arabia</small><b>Aain Valuation</b><strong>39,806 clicks and engagements</strong><span>1.95 SAR average cost on 77,662 SAR spend</span>', '<small>إعلانات جوجل، السعودية</small><b>عائن للتقييم</b><strong>39,806 نقرة وتفاعلًا</strong><span>متوسط التكلفة 1.95 ريال من إنفاق 77,662 ريالًا</span>'),
('Enlarge screenshot: Aain Valuation', 'تكبير الصورة: عائن للتقييم'),
('Ads manager results: Aain Valuation', 'نتائج مدير الإعلانات: عائن للتقييم'),
('<small>Meta, Saudi Arabia</small><b>Straumann</b><strong>11.7M impressions</strong><span>53 ads on 42,970 SAR spend</span>', '<small>ميتا، السعودية</small><b>Straumann</b><strong>11.7 مليون ظهور</strong><span>53 إعلانًا بإنفاق 42,970 ريالًا</span>'),
('Enlarge screenshot: Straumann', 'تكبير الصورة: Straumann'),
('Ads manager results: Straumann', 'نتائج مدير الإعلانات: Straumann'),
('<small>TikTok Ads, Saudi Arabia</small><b>Étoile</b><strong>7.3M impressions</strong><span>March to July 2024</span>', '<small>إعلانات تيك توك، السعودية</small><b>Étoile</b><strong>7.3 ملايين ظهور</strong><span>من مارس إلى يوليو 2024</span>'),
('Enlarge screenshot: Étoile', 'تكبير الصورة: Étoile'),
('Ads manager results: Étoile', 'نتائج مدير الإعلانات: Étoile'),
('<small>TikTok Ads, Saudi Arabia</small><b>Kleen Gaming</b><strong>0.05 SAR per click</strong><span>3.6M impressions on 20,601 SAR spend</span>', '<small>إعلانات تيك توك، السعودية</small><b>Kleen Gaming</b><strong>0.05 ريال للنقرة</strong><span>3.6 ملايين ظهور بإنفاق 20,601 ريال</span>'),
('Enlarge screenshot: Kleen Gaming', 'تكبير الصورة: Kleen Gaming'),
('Ads manager results: Kleen Gaming', 'نتائج مدير الإعلانات: Kleen Gaming'),
('<small>Meta, Egypt</small><b>Shapers</b><strong>3,410 conversations</strong><span>11.74 EGP per conversation</span>', '<small>ميتا، مصر</small><b>Shapers</b><strong>3,410 محادثات</strong><span>11.74 جنيهًا للمحادثة</span>'),
('Enlarge screenshot: Shapers', 'تكبير الصورة: Shapers'),
('Ads manager results: Shapers', 'نتائج مدير الإعلانات: Shapers'),
('<small>Meta, Egypt</small><b>Le Mariage Orabi</b><strong>3.52 EGP per conversation</strong><span>4,343 conversations from the top ad</span>', '<small>ميتا، مصر</small><b>Le Mariage Orabi</b><strong>3.52 جنيه للمحادثة</strong><span>4,343 محادثة من أفضل إعلان</span>'),
('Enlarge screenshot: Le Mariage Orabi', 'تكبير الصورة: Le Mariage Orabi'),
('Ads manager results: Le Mariage Orabi', 'نتائج مدير الإعلانات: Le Mariage Orabi'),
('<small>Meta lead forms, Egypt</small><b>New property launches</b><strong>223 leads</strong><span>72.53 EGP per lead on average</span>', '<small>نماذج ميتا، مصر</small><b>مشاريع عقارية جديدة</b><strong>223 عميلًا محتملًا</strong><span>72.53 جنيهًا للعميل في المتوسط</span>'),
('Enlarge screenshot: New property launches', 'تكبير الصورة: مشاريع عقارية جديدة'),
('Ads manager results: New property launches', 'نتائج مدير الإعلانات: مشاريع عقارية جديدة'),
('<small>Meta, restaurant</small><b>El Sheikh</b><strong>$0.18 per conversation</strong><span>584 conversations from six ads</span>', '<small>ميتا، مطعم</small><b>الشيخ</b><strong>0.18 دولار للمحادثة</strong><span>584 محادثة من ستة إعلانات</span>'),
('Enlarge screenshot: El Sheikh', 'تكبير الصورة: الشيخ'),
('Ads manager results: El Sheikh', 'نتائج مدير الإعلانات: الشيخ'),
('<small>Meta, Ain Sokhna</small><b>Amexco Paradise</b><strong>882,347 impressions</strong><span>Best ad: 382 conversations at 25.53 EGP</span>', '<small>ميتا، العين السخنة</small><b>Amexco Paradise</b><strong>882,347 ظهورًا</strong><span>أفضل إعلان: 382 محادثة بتكلفة 25.53 جنيهًا</span>'),
('Enlarge screenshot: Amexco Paradise', 'تكبير الصورة: Amexco Paradise'),
('Ads manager results: Amexco Paradise', 'نتائج مدير الإعلانات: Amexco Paradise'),
('<small>Meta, orthopedic clinic</small><b>Dr. Amr Elders</b><strong>883,149 impressions</strong><span>From 0.01 EGP per engagement</span>', '<small>ميتا، عيادة عظام</small><b>د. عمرو الدرس</b><strong>883,149 ظهورًا</strong><span>ابتداءً من 0.01 جنيه للتفاعل</span>'),
('Enlarge screenshot: Dr. Amr Elders', 'تكبير الصورة: د. عمرو الدرس'),
('Ads manager results: Dr. Amr Elders', 'نتائج مدير الإعلانات: د. عمرو الدرس'),
('<small>Meta, Egypt</small><b>Honda Power Products</b><strong>0.47 EGP per follower</strong><span>4,156 followers or likes from one ad</span>', '<small>ميتا، مصر</small><b>Honda Power Products</b><strong>0.47 جنيه للمتابع</strong><span>4,156 متابعة أو إعجابًا من إعلان واحد</span>'),
('Enlarge screenshot: Honda Power Products', 'تكبير الصورة: Honda Power Products'),
('Ads manager results: Honda Power Products', 'نتائج مدير الإعلانات: Honda Power Products'),
('Straight from the ad accounts', 'من داخل الحسابات الإعلانية'),
('Result tables from the ad platforms. Tap one to read it. Account names and IDs are cropped out.', 'جداول النتائج من منصات الإعلان. اضغط أي صورة لقراءتها. حُذفت أسماء الحسابات وأرقامها.'),
('5 cases, 12 accounts', '5 دراسات و12 حسابًا'),
('<small>11.7M impressions</small></button>', '<small>11.7 مليون ظهور</small></button>'),
('Travel and events', 'السفر والمناسبات'),
('<small>3.52 EGP per conversation</small></button>', '<small>3.52 جنيه للمحادثة</small></button>'),
('>Close<', '>إغلاق<'),
("Largest CPA reduction, through structure, creative &amp; tracking fixes","أعلى خفض تحقق في تكلفة الاكتساب، بمعالجة الهيكل والمحتوى الإعلاني والتتبُّع"),
(">About<",">نبذة<"),(">Services<",">الخدمات<"),
("One person for the ads","شخص واحد للإعلانات"),("and the data behind them.","والبيانات التي وراءها."),
("I started in 2019 moderating pages and moved into media buying account by account. Today I plan, buy and report for brands in Saudi Arabia, the UAE and Egypt.","بدأت عام 2019 بإدارة الصفحات، ثم انتقلت إلى شراء الإعلانات حسابًا بعد حساب. واليوم أخطط الحملات وأديرها وأعدّ تقاريرها لعلامات تجارية في السعودية والإمارات ومصر."),
("I also set up the Pixel, Conversions API, GTM and GA4 myself. When a number looks wrong, you ask one person, and it gets fixed at the source.","وأُعِدّ بنفسي البكسل وواجهة التحويلات وGTM وGA4. فإذا بدا رقم غير صحيح، تسأل شخصًا واحدًا ويُعالَج الخطأ من مصدره."),
("Current role","الدور الحالي"),("Senior Media Buyer, Tafasil Co.","مشترٍ إعلاني أول، وكالة تفاصيل"),
(">Markets<",">الأسواق<"),("Saudi Arabia, UAE, Egypt","السعودية، الإمارات، مصر"),
(">Industries<",">القطاعات<"),("E-commerce, healthcare, real estate, food &amp; beverage, travel, gaming","التجارة الإلكترونية، الرعاية الصحية، العقارات، الأغذية والمشروبات، السفر، الألعاب"),
(">Languages<",">اللغات<"),("Arabic (native), English","العربية (لغة أم)، الإنجليزية"),
("Based in","المقر"),("Cairo, working remotely","القاهرة، والعمل عن بُعد"),
("Filter results by platform","تصفية النتائج حسب المنصة"),(">Industry<",">القطاع<"),(">Platform<",">المنصة<"),(">All<",">الكل<"),(">Meta<",">ميتا<"),(">TikTok<",">تيك توك<"),(">Google<",">جوجل<"),
("No published results for this mix yet.","لا توجد نتائج منشورة لهذا الاختيار حتى الآن."),("Show all results","عرض كل النتائج"),
('aria-label="Message me on WhatsApp"','aria-label="راسلني على واتساب"'),
(">Online store<",">المتجر الإلكتروني<"),(">Facebook page<",">صفحة فيسبوك<"),
("Custom white PlayStation controller from the Kleen Gaming online store","يد تحكم بلايستيشن بيضاء مخصصة من متجر كلين قيمنق"),
("Best-selling shapewear on the Shapers online store","المشدات الأكثر مبيعًا في متجر Shapers"),
("Étoile sweets: red velvet roll, boxed biscuits, éclairs and chocolate cakes, from its TikTok videos","حلويات إيتوال: رول ريد فيلفت وبسكويت وإكلير وكيك شوكولاتة، من فيديوهات تيك توك"),
("Makan Mall brand cover by El Doha Urban Development","غلاف مكان مول من الدوحة للتنمية العمرانية"),
("Dr. Samar Samir physical therapy and nutrition center brand cover","غلاف مركز د. سمر سمير للعلاج الطبيعي والتغذية"),
("Filter results by industry","تصفية النتائج حسب القطاع"),
("All results","كل النتائج"),("5 case studies","5 دراسات حالة"),(">E-commerce<",">التجارة الإلكترونية<"),("5.01x ROAS<","عائد 5.01x<"),
("Food &amp; sweets","الأغذية والحلويات"),("7M+ views on TikTok","أكثر من 7 ملايين مشاهدة"),(">Property<",">العقارات<"),("27 EGP per lead","27 جنيهًا للعميل"),
(">Clinics<",">العيادات<"),("Second branch opened","افتتاح فرع ثانٍ"),
("Working together","طريقة العمل"),("From first look","من المراجعة الأولى"),("to scale.","إلى التوسّع."),
("The same four steps on every account, whatever the budget.","الخطوات الأربع نفسها في كل حساب، أيًّا كانت الميزانية."),
(">Review<",">المراجعة<"),("I go through the account, the offer and the tracking, then tell you plainly what I would fix first.","أراجع الحساب والعرض والتتبُّع، ثم أخبرك بوضوح بما أبدأ بإصلاحه."),
(">Plan<",">الخطة<"),("Objectives, budget split, audiences and target numbers, written down before any money is spent.","الأهداف وتوزيع الميزانية والجماهير والأرقام المستهدفة، مكتوبة قبل إنفاق أي مبلغ."),
("Launch and test","الإطلاق والاختبار"),("Tracking is checked first. Then campaigns go live as structured tests of audience, creative and offer.","يُفحص التتبُّع أولًا، ثم تنطلق الحملات كاختبارات منظمة للجمهور والمحتوى الإعلاني والعرض."),
("Scale and report","التوسّع والتقارير"),("Budget moves to what holds its return. Every month you see what worked, what didn't and what comes next.","تنتقل الميزانية إلى ما يحافظ على عائده. وكل شهر ترى ما نجح وما لم ينجح وما الخطوة التالية."),
("Your name","الاسم"),("Business or industry","النشاط التجاري"),("Target market","السوق المستهدف"),
(">Saudi Arabia</option>",">السعودية</option>"),(">UAE</option>",">الإمارات</option>"),(">Egypt</option>",">مصر</option>"),("Other Gulf market","سوق خليجي آخر"),("Somewhere else","سوق آخر"),
("Monthly ad budget (USD)","الميزانية الإعلانية الشهرية (بالدولار)"),("Under $1,000","أقل من 1,000 دولار"),("$1,000 to $5,000","من 1,000 إلى 5,000 دولار"),("$5,000 to $10,000","من 5,000 إلى 10,000 دولار"),("Over $10,000","أكثر من 10,000 دولار"),("Not decided yet","لم تُحدَّد بعد"),
("Platforms you want","المنصات المطلوبة"),("<span>Meta</span>","<span>ميتا</span>"),("<span>TikTok</span>","<span>تيك توك</span>"),("<span>Google</span>","<span>جوجل</span>"),("<span>Snapchat</span>","<span>سناب شات</span>"),
("What do you need to achieve? (optional)","ما الذي تريد تحقيقه؟ (اختياري)"),("Send on WhatsApp","إرسال عبر واتساب"),
("Opens WhatsApp with your answers filled in. This site stores nothing.","يفتح واتساب وإجاباتك مكتوبة. لا يحفظ الموقع أي بيانات."),
("Hazem Khamis, Performance Marketer","حازم خميس، متخصص في تسويق الأداء"),
# nav + identity
("Cairo · Egypt &amp; Gulf", "القاهرة · مصر والخليج"),
(">Results<", ">النتائج<"), (">Brands<", ">العلامات التجارية<"),
(">Case Studies<", ">دراسات الحالة<"), (">Experience<", ">الخبرة<"),
(">Videos<", ">الفيديوهات<"), (">Email Me<", ">تواصل معي<"),
# hero
("Performance Marketing · Paid Media + Tracking", "تسويق الأداء · إعلانات مدفوعة وتتبُّع"),
("Growth you can", "نموٌّ قابل"), ("measure.", "للقياس."),
("— a Performance Marketer with", "— متخصص في تسويق الأداء، بخبرة"),
("6 years", "6 سنوات"),
("buying media across Egypt, Saudi Arabia and the Gulf. I don't just run ads. I build the tracking underneath them, so every pound and riyal is accounted for.",
 "في شراء الإعلانات في مصر والسعودية ودول الخليج. لا أكتفي بتشغيل الإعلانات، بل أبني نظام التتبُّع الذي يقوم عليه قياسها، ليكون كل جنيه وكل ريال محسوبًا بدقة."),
("Meta · TikTok · Google Ads · Snapchat — with Pixel, CAPI, GTM, data layer and GA4 owned end-to-end. Available for senior roles and freelance engagements, remote.",
 "ميتا · تيك توك · إعلانات جوجل · سناب شات — مع إدارة كاملة للبكسل وواجهة التحويلات (CAPI) وGoogle Tag Manager وطبقة البيانات وGA4. متاح للأدوار القيادية والتعاقدات المستقلة، عن بُعد."),
("Message me on WhatsApp →", "راسلني على واتساب ←"),
(">Download CV (PDF)<", ">تحميل السيرة الذاتية (PDF)<"),

(">Email me<", ">راسلني بالبريد<"),
(">WhatsApp<", ">واتساب<"),
("Cairo, Egypt (EET) — one tap to chat", "القاهرة، مصر (EET) — بضغطة واحدة"),
# numbers
("Brands grown across EG, KSA, UAE &amp; the wider Gulf", "علامة تجارية نمَت في مصر والسعودية والإمارات ودول الخليج"),
("Video views generated across paid and organic campaigns", "مشاهدة فيديو عبر حملات مدفوعة وطبيعية"),
("ROAS — Kleen Gaming, built from zero ad infrastructure", "عائد على الإنفاق الإعلاني — Kleen Gaming، من دون أي بنية إعلانية سابقة"),

("Results from client work since 2019, as recorded in my portfolio. Selected figures are detailed in the case studies below.",
 "نتائج من أعمال فعلية مع عملاء منذ 2019، كما هي موثّقة في ملف أعمالي. وتفاصيل عدد من هذه الأرقام واردة في دراسات الحالة أدناه."),
("Brands I've driven growth for", "علامات تجارية حققت لها نموًا"),
# case studies
(">Selected Work<", ">أعمال مختارة<"),
("Case studies,", "دراسات حالة،"), ("not claims.", "لا ادّعاءات."),
("Each engagement started with a different problem — no infrastructure, weak delivery, or spend without proof. Here's what changed.",
 "بدأ كل حساب بمشكلة مختلفة: غياب البنية التحتية للقياس، أو ضعف في التسليم، أو إنفاق بلا دليل على جدواه. وهذا ما تغيّر."),
("From the portfolio · ", "من الأعمال · "),
("Visit the account ↗", "زيارة الحساب ↗"),
("Gaming e-commerce · Saudi Arabia · Built from zero", "متجر ألعاب إلكتروني · السعودية · بُني من الصفر"),
("Highest ROAS", "أعلى عائد"),
("No pixel, no catalog, no prior ad history. I built the full stack — tracking, catalog and campaign structure — then scaled spend only where the return held.",
 "لا بكسل، ولا كتالوج، ولا سجل إعلاني سابق. بنيت المنظومة كاملة — التتبُّع والكتالوج وهيكل الحملات — ثم وسّعت الإنفاق في المواضع التي ثبت فيها العائد وحدها."),
("Revenue in 2 months", "إيرادات خلال شهرين"),
("Return on ad spend", "عائد على الإنفاق الإعلاني"),
("Ad spend managed", "إنفاق إعلاني مُدار"),
("Takeaway for decision-makers:", "الخلاصة لصنّاع القرار:"),
("infrastructure first, scale second — that's why the ROAS held as spend grew.",
 "البنية أولًا ثم التوسّع — ولهذا ظل العائد ثابتًا مع نمو الإنفاق."),
("Shapewear e-commerce · Egypt", "متجر ملابس تنحيف إلكتروني · مصر"),
("+275% Orders", "+275% طلبات"),
("A brand priced at 3× its competitors, held back by delivery failures as much as media. We fixed the funnel and the offer together.",
 "علامة تجارية سعرها ثلاثة أضعاف منافسيها، وكان إخفاق التسليم يعوقها بقدر ما يعوقها الإعلان. عالجنا مسار البيع والعرض معًا."),
("Monthly orders", "طلبات شهرية"), ("Delivery rate", "معدل التسليم"),
("Spend, profitable at 3× price", "إنفاق، مع ربحية عند ثلاثة أضعاف السعر"),
("F&amp;B / Sweets · Saudi Arabia · TikTok-first", "أغذية وحلويات · السعودية · تيك توك أولًا"),
("7M+ Views", "+7 ملايين مشاهدة"),
("A TikTok-led push built around native, product-first creative — reach that converted into a real, engaged audience, not just impressions.",
 "حملة على تيك توك قائمة على محتوى إعلاني طبيعي يضع المنتج في المقدمة — وصول تحوّل إلى جمهور حقيقي متفاعل، لا مجرد مرات ظهور."),
("TikTok views", "مشاهدة على تيك توك"), (">Likes<", ">إعجاب<"),
("Engagement · 20k new followers", "تفاعل · 20 ألف متابع جديد"),
("Real estate · Egypt · Pre-construction", "عقارات · مصر · قبل الإنشاء"),
("27 EGP / Lead", "27 جنيهًا للعميل"),
("Selling units that don't exist yet means the lead has to be genuinely qualified. Tight targeting and a fast follow-up loop kept cost low without diluting quality.",
 "بيع وحدات لم تُبنَ بعد يستلزم أن يكون العميل المحتمل مؤهلًا فعلًا. استهداف دقيق ودورة متابعة سريعة أبقيا التكلفة منخفضة دون المساس بالجودة."),
("Per qualified lead", "لكل عميل مؤهل"), ("Followers in 1 week", "متابع خلال أسبوع"),
("Physical therapy &amp; nutrition · Cairo", "علاج طبيعي وتغذية · القاهرة"),
("2nd Branch", "فرع ثانٍ"),
("Low-cost call leads plus a full rebrand. Bookings grew enough for the practice to open a second branch in Cairo.",
 "عملاء عبر المكالمات بتكلفة منخفضة، مع إعادة بناء كاملة للهوية. نمت الحجوزات بما سمح للعيادة بافتتاح فرع ثانٍ في القاهرة."),
("Branch opened on the back of growth", "فرع افتُتح نتيجة النمو"),
(">Calls<", ">مكالمات<"), ("Low-cost, high-intent lead format", "صيغة عملاء منخفضة التكلفة وعالية النية الشرائية"),
# brands grid
(">Client Brands<", ">علامات العملاء<"),
("40+ brands.", "أكثر من 40 علامة."), ("These are the logos.", "هذه شعاراتها."),
("Real accounts from my portfolio — plus Camino, and Tafasil, the agency I work at now. Tap any linked logo to open the brand's own account; hover to see it in its own colours.",
 "حسابات فعلية من أعمالي، إضافة إلى Camino ووكالة تفاصيل التي أعمل بها حاليًا. اضغط أي شعار مرتبط لفتح حساب العلامة."),
("Client accounts and current work, 2019–present. Account links are taken from my portfolio.",
 "حسابات عملاء وأعمال جارية، من 2019 حتى اليوم. روابط الحسابات مأخوذة من ملف أعمالي."),
("Trips &amp; Adventures · Saudi Arabia", "رحلات ومغامرات · السعودية"),
("Agency · Saudi Arabia · Senior Media Buyer here since 2025", "وكالة · السعودية · مشترٍ إعلاني أول منذ 2025"),
(">Sweets · Saudi Arabia<", ">حلويات · السعودية<"),
(">Gaming E-commerce · Saudi Arabia<", ">متجر ألعاب إلكتروني · السعودية<"),
(">Shapewear E-commerce · Egypt<", ">متجر ملابس تنحيف إلكتروني · مصر<"),
(">Power Equipment<", ">معدات طاقة<"), (">Power Products<", ">منتجات طاقة<"),
(">Real Estate · New Capital<", ">عقارات · العاصمة الإدارية<"),
(">Real Estate · Egypt<", ">عقارات · مصر<"), (">Real Estate<", ">عقارات<"),
(">Dental Clinics<", ">عيادات أسنان<"),
(">Physical Therapy &amp; Nutrition<", ">علاج طبيعي وتغذية<"),
(">Physical Therapy & Nutrition<", ">علاج طبيعي وتغذية<"),
(">Orthopedic Clinic<", ">عيادة عظام<"), (">Dental Implants<", ">زراعة أسنان<"),
(">Veterinary Clinic<", ">عيادة بيطرية<"),
(">Valuation · Saudi Arabia<", ">تقييم · السعودية<"),
(">Restaurant · Saudi Arabia<", ">مطعم · السعودية<"),
(">Café &amp; Restaurant<", ">مقهى ومطعم<"), (">Café & Restaurant<", ">مقهى ومطعم<"),
(">Burger Restaurant<", ">مطعم برجر<"),
(">Seafood Restaurant<", ">مطعم مأكولات بحرية<"), (">Restaurant<", ">مطعم<"),
(">Lifestyle Gadgets · London<", ">أجهزة وأسلوب حياة · لندن<"),
(">Resorts · Ain Sokhna<", ">منتجعات · العين السخنة<"),
(">Weddings &amp; Events<", ">أفراح ومناسبات<"), (">Weddings & Events<", ">أفراح ومناسبات<"),
(">Since 1991<", ">منذ 1991<"), (">Travel<", ">سفر<"),
(">Fitness Equipment<", ">معدات رياضية<"), (">Pharmacy<", ">صيدلية<"),
(">BBQ Restaurant<", ">مطعم مشويات<"),
(">Installments · الوحدة للتقسيط<", ">الوحدة للتقسيط<"),
(">Kids<", ">أطفال<"), (">Beauty<", ">تجميل<"),
(">A Touch of Elegance<", ">لمسة أناقة<"),
("Étoile — Saudi Sweets", "Étoile — حلويات سعودية"),
# services
(">What I Do<", ">ما أقدّمه<"),
("Media buying with the", "شراء إعلانات مصحوب"),
("tracking to prove it.", "بتتبُّع يُثبت نتائجه."),
("Most media buyers hand you a dashboard. I hand you a system — campaigns, measurement and reporting that agree with each other.",
 "معظم المشترين الإعلانيين يسلّمونك لوحة بيانات. أنا أسلّمك نظامًا متكاملًا: حملات وقياس وتقارير تتفق أرقامها معًا."),
("Paid Media Strategy &amp; Buying", "استراتيجية الإعلانات المدفوعة وشراؤها"),
("Meta · TikTok · Google · Snapchat", "ميتا · تيك توك · جوجل · سناب شات"),
("Full-funnel campaign architecture — prospecting, retargeting and scaling — with budgets allocated by evidence, not habit. Up to 30% of ad budgets saved by cutting waste.",
 "هيكل حملات يغطي مسار الشراء كاملًا — استكشاف وإعادة استهداف وتوسّع — مع توزيع الميزانيات بناءً على الأدلة لا على العادة. وفّرت ما يصل إلى 30% من ميزانيات الإعلان بتقليص الهدر."),
("Tracking &amp; Analytics", "التتبُّع والتحليلات"),
("The part most buyers skip", "الجزء الذي يتجاوزه معظم المشترين"),
("Pixel and Conversions API setup, GTM containers, data layer implementation and GA4 — so platform numbers, CRM numbers and revenue actually match.",
 "إعداد البكسل وواجهة التحويلات، وحاويات Google Tag Manager، وتنفيذ طبقة البيانات وGA4 — حتى تتطابق أرقام المنصات وأرقام نظام إدارة العملاء والإيرادات فعليًا."),
("Creative &amp; Offer Testing", "اختبار المحتوى الإعلاني والعروض"),
("Structured testing of hooks, formats and offers — Reels, carousels, UGC-style video — with clear kill and scale rules, so winners get budget fast and losers don't drain it.",
 "اختبار منهجي للمقدمات الجاذبة والصيغ والعروض — ريلز وكاروسيل وفيديو بأسلوب محتوى المستخدمين — بقواعد واضحة للإيقاف والتوسّع، فيحصل الناجح على الميزانية سريعًا ولا يستنزفها الفاشل."),
("Reporting That Drives Decisions", "تقارير تقود إلى قرار"),
("Monthly reporting tied to business outcomes — orders, qualified leads, ROAS — not vanity metrics. What worked, what didn't, and what happens next.",
 "تقارير شهرية مرتبطة بنتائج العمل — الطلبات والعملاء المؤهلون والعائد على الإنفاق — لا بمؤشرات شكلية. ما الذي نجح، وما الذي لم ينجح، وما الخطوة التالية."),
("n8n Automation", "أتمتة n8n"),
(">Egypt<", ">مصر<"), (">Saudi Arabia<", ">السعودية<"), ("UAE &amp; Gulf", "الإمارات والخليج"),
# experience
("Six years,", "ست سنوات،"), ("one direction.", "في اتجاه واحد."),
("From moderation and social media in 2019 to senior performance roles today — every step closer to revenue.",
 "من إدارة التعليقات ووسائل التواصل عام 2019 إلى أدوار أداء قيادية اليوم — كل خطوة أقرب إلى الإيراد."),
("2025 — Present", "2025 — حتى الآن"),
(">Senior Media Buyer<", ">مشترٍ إعلاني أول<"),
("<h3>Senior Media Buyer ", "<h3>مشترٍ إعلاني أول "),
("<h3>Media Buyer ", "<h3>مشترٍ إعلاني "),
(">Data Layer<", ">طبقة البيانات<"),
(">Meta Ads<", ">إعلانات ميتا<"), (">TikTok Ads<", ">إعلانات تيك توك<"),
(">Google Ads<", ">إعلانات جوجل<"), (">Snapchat Ads<", ">إعلانات سناب شات<"),
("— Saudi Arabia, Remote", "— السعودية، عن بُعد"),
("Performance media for Saudi clients across education, luxury retail and services — media planning, buying and monthly reporting.",
 "إعلانات أداء لعملاء سعوديين في قطاعات التعليم والتجزئة الفاخرة والخدمات — تخطيط إعلامي وشراء وتقارير شهرية."),
("Senior buying role across paid social and search, with tracking ownership.",
 "دور شراء أول في الإعلانات الاجتماعية المدفوعة والبحث، مع المسؤولية الكاملة عن التتبُّع."),
(">Media Buyer<", ">مشترٍ إعلاني<"),
("Campaign management across Meta, TikTok and Google for multiple client accounts.",
 "إدارة حملات على ميتا وتيك توك وجوجل لعدد من حسابات العملاء."),
("Social Media Specialist", "أخصائي وسائل تواصل اجتماعي"),
("Content and community foundations — the audience insight that still informs creative testing today.",
 "أسس المحتوى وبناء المجتمع — فهم الجمهور الذي ما زال يوجّه اختبار المحتوى الإعلاني حتى اليوم."),
("Moderator &amp; Social Media", "إدارة تعليقات ووسائل تواصل"),
("Where it started: moderation, community and the first paid campaigns.",
 "حيث بدأت المسيرة: إدارة التعليقات والمجتمع وأولى الحملات المدفوعة."),
(">Certifications<", ">الشهادات<"),
("Social Media Management", "إدارة وسائل التواصل الاجتماعي"),
("Advanced Digital Marketing Nanodegree", "شهادة النانودجري في التسويق الرقمي المتقدم"),
("Fundamentals of Digital Marketing", "أساسيات التسويق الرقمي"),
(">Education<", ">التعليم<"),
("B.Sc. Commerce — Marketing", "بكالوريوس تجارة — تسويق"),
("Higher Institute of Administrative Sciences (ASA)", "المعهد العالي للعلوم الإدارية (ASA)"),
("Working languages: Arabic (native) and English — client deliverables in white / Modern Standard Arabic, reporting in English where needed.",
 "لغتا العمل: العربية (لغة أم) والإنجليزية — مخرجات العملاء بالعربية الفصحى، والتقارير بالإنجليزية عند الحاجة."),
# contact
(">Next Step<", ">الخطوة التالية<"),
("Have a budget that needs", "لديك ميزانية تحتاج"),
("to perform?", "إلى نتائج؟"),
("Send me the account, the product, or just the problem. I'll reply with an honest read on what I'd do first — no pitch deck required.",
 "أرسل لي الحساب أو المنتج أو المشكلة فحسب، وسأرد برأي صريح في أول ما كنت سأفعله — دون الحاجة إلى عرض تقديمي."),
(">Email<", ">البريد الإلكتروني<"),
("Fastest reply — usually same day", "أسرع رد — في اليوم نفسه غالبًا"),
("Phone / WhatsApp", "هاتف / واتساب"),
("Cairo, Egypt (GMT+2)", "القاهرة، مصر (توقيت +2)"),
("Full history &amp; recommendations", "السيرة الكاملة والتوصيات"),
("© Hazem Khamis — Performance Marketer, Cairo. Working across Egypt, Saudi Arabia &amp; the Gulf.",
 "© حازم خميس — تسويق الأداء، القاهرة. أعمل في مصر والسعودية ودول الخليج."),
("Back to top ↑", "إلى الأعلى ↑"),
(">Hazem Khamis<", ">حازم خميس<"),
("I'm", "أنا"),
]
for en, ar in sorted(TR, key=lambda x: -len(x[0])):
    h = h.replace(en, ar)

# ---------- 2. document shell ----------
h = h.replace('<html lang="en">', '<html lang="ar" dir="rtl">', 1)
h = h.replace('<body>', '<body dir="rtl">', 1)
h = re.sub(r'<title>.*?</title>',
           '<title>حازم خميس — تسويق الأداء | إعلانات مدفوعة وتتبُّع</title>', h, count=1, flags=re.S)
h = re.sub(r'<meta name="description" content="[^"]*" />',
           '<meta name="description" content="متخصص في تسويق الأداء بخبرة 6 سنوات في شراء الإعلانات في مصر والسعودية والخليج. ميتا وتيك توك وجوجل وسناب شات، مع إدارة كاملة للتتبُّع والقياس." />',
           h, count=1)
h = re.sub(r'\n?<link rel="alternate" hreflang="[^"]*" href="[^"]*" />', '', h)
h = h.replace('<link rel="canonical" href="https://hazemkhamis.online/" />',
  '<link rel="canonical" href="https://hazemkhamis.online/ar/" />\n'
  '<link rel="alternate" hreflang="en" href="https://hazemkhamis.online/" />\n'
  '<link rel="alternate" hreflang="ar" href="https://hazemkhamis.online/ar/" />\n'
  '<link rel="alternate" hreflang="x-default" href="https://hazemkhamis.online/" />', 1)
h = h.replace('<meta property="og:url" content="https://hazemkhamis.online/" />',
              '<meta property="og:url" content="https://hazemkhamis.online/ar/" />', 1)
h = h.replace('<meta property="og:locale" content="en_US" />',
              '<meta property="og:locale" content="ar_EG" />', 1)
h = h.replace('"inLanguage": "en"', '"inLanguage": "ar"')
# Arabic webfont
h = re.sub(r'(<link rel="preload" as="style" href=")[^"]*(">)',
           r'\1https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700&amp;display=swap\2', h, count=1)
h = re.sub(r'(<link href=")https://fonts\.googleapis\.com/css2[^"]*(" rel="stylesheet">)',
           r'\1https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700&amp;display=swap\2', h, count=1)
# internal links back to the English site stay absolute
h = h.replace('href="/videos/"', 'href="/ar/videos/"')
h = h.replace('<a class="lang" href="/ar/" hreflang="ar">العربية</a>',
              '<a class="lang" href="/" hreflang="en">English</a>')
h = h.replace('text=Hello%20Hazem%2C%20I%20saw%20your%20portfolio%20and%20would%20like%20to%20discuss%20an%20opportunity.',
              'text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85%20%D8%AD%D8%A7%D8%B2%D9%85%D8%8C%20%D8%A7%D8%B7%D9%91%D9%84%D8%B9%D8%AA%20%D8%B9%D9%84%D9%89%20%D9%85%D9%88%D9%82%D8%B9%D9%83%20%D9%88%D8%A3%D9%88%D8%AF%D9%91%20%D9%85%D9%86%D8%A7%D9%82%D8%B4%D8%A9%20%D9%81%D8%B1%D8%B5%D8%A9%20%D8%B9%D9%85%D9%84.')
ARSOC = ("متخصص في تسويق الأداء — إعلانات مدفوعة وتتبُّع في مصر والسعودية والخليج. "
         "عائد 5.01x في دراسة حالة Kleen Gaming. ميتا وتيك توك وجوجل وسناب شات.")
h = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1)+ARSOC+m.group(2), h, count=1)
h = re.sub(r'(<meta name="twitter:description" content=")[^"]*(")', lambda m: m.group(1)+ARSOC+m.group(2), h, count=1)
h = h.replace('src="assets/', 'src="/assets/')
h = h.replace('href="assets/', 'href="/assets/')

# ---------- 3. RTL style overrides ----------
RTL = """
/* ---- Arabic / RTL ---- */
body{font-family:"IBM Plex Sans Arabic",system-ui,sans-serif}
h1,h2,h3,.case h3,.contact h2,h1 em,h2 em{font-family:"IBM Plex Sans Arabic",system-ui,sans-serif!important;
  font-style:normal!important;letter-spacing:0!important;font-weight:700}
h1{line-height:1.25}
h2{line-height:1.3}
h2 em{font-weight:600!important}
.top-links{justify-content:flex-start}
.panel li span,.contact-card span{text-align:left}
.case-visual .v-tag{left:auto;right:14px}
a.brand::after{right:auto;left:12px;content:"\\2196"}
.num-cell b{direction:ltr;display:inline-block}
.sec-head p{text-align:right}
.lang-switch{margin-top:16px;font-size:13px}
.lang-switch a{color:var(--gold2);text-decoration:none;font-weight:700}
/* bidi: let each run pick its own direction so numbers, latin names and dates read correctly */
.job-date,.num-cell p,.job h3 span,.contact-card strong,.contact-card span,
.hero-ctas .btn-ghost,.panel li span,.brand p,.case .brand-sub,.metric span,.vdate,
.brands-note,.numbers-note{unicode-bidi:plaintext}
.hero-ctas .btn-ghost{direction:ltr}
.metric b{direction:ltr;display:inline-block}
.steps li::before{font-family:inherit}
"""
h = h.replace('</style>', RTL + '\n</style>', 1)

# language switch link under the hero
h = h.replace('<p class="hero-meta">',
  '<p class="lang-switch"><a href="/" hreflang="en">Read in English</a></p>\n      <p class="hero-meta">', 1)

out = ROOT / "ar"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(h, encoding="utf-8")
left = len(re.findall(r'[A-Za-z]{4,}', re.sub(r'<[^>]+>|<style.*?</style>|<script.*?</script>', '',
        re.search(r'<body.*?</body>', h, re.S).group(0), flags=re.S)))
print("ar/index.html written:", len(h), "bytes | latin words left in body text:", left)
