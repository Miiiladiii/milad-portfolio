#!/usr/bin/env python3
# Generates the multi-page portfolio. Run: python3 build.py
import os, json, html
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import fa_date
DOMAIN = "https://hamyar.ir"   # planned domain; change here if different
LIVE = "--live" in sys.argv     # until the domain is live, pages are noindex
NAME = "میلاد شیخ"

# ---------------- shared projects ----------------
def proj(title, badge, bcls, problem, built, result, nums):
    n = "".join(f"<span>{x}</span>" for x in nums)
    return f'''<article class="proj">
<div class="proj-head"><h3>{title}</h3><span class="badge {bcls}">{badge}</span></div>
<dl><div><dt>مشکل</dt><dd>{problem}</dd></div><div><dt>چه ساختم</dt><dd>{built}</dd></div><div><dt>نتیجه</dt><dd>{result}</dd></div></dl>
<div class="nums">{n}</div></article>'''

def small(title, badge, bcls, text, res):
    return f'''<article class="card"><span class="badge {bcls}">{badge}</span><h3 style="margin-top:8px">{title}</h3><p>{text}</p><p class="result">{res}</p></article>'''

P = {}
P["pw"] = proj("ربات پاسخ به درخواست بازیابی رمز عبور", "فعال", "badge-live",
  "حدود ۵۰ تیکت ریست رمز در ماه. قفل شدن حساب یعنی از کار افتادن ویندوز، ایمیل، Teams و VPN.",
  "ربات تیکت‌های جدید را می‌خواند، درخواست رمز ساده را از موارد مشکوک جدا می‌کند و لینک پورتال فارسی خودخدمتی را می‌فرستد. پورتال با Microsoft Authenticator و Active Directory کار می‌کند. موارد مشکوک با توضیح به کارشناس می‌رسد.",
  "تست فقط‌خواندنی روی ۱۴٬۶۹۲ از ۱۴٬۶۹۳ حساب واقعی کامل شد. هزینه‌ی لایسنس و پیامک صفر. بدون شمارش حساب‌ها، زیر حد قفل AD و با لاگ ممیزی.",
  ["۱۱۷ تست خودکار پورتال", "$۰ هزینه", "Python · Active Directory · Docker"])
P["coord"] = proj("سامانه‌ی هماهنگ‌کننده‌ی سرویس‌دسک", "حالت سایه", "badge-pilot",
  "در ۶ ماه، ۴۳٬۱۱۵ تیکت در ۷۳ تیم. تقریباً نیمی از ارجاع‌ها را یک هماهنگ‌کننده دستی انجام می‌داد.",
  "هر تیکت یک‌بار خوانده می‌شود، تیم و کارشناس مناسب با قوانین، مدل یادگیری ماشین و تقسیم عادلانه‌ی بار انتخاب می‌شود و درخواست‌های چندبخشی برای ربات‌ها تقسیم می‌شود. پنل مدیریت فقط‌خواندنی دارد.",
  "روی هفته‌های دیده‌نشده: دقت ارجاع تیم ۹۷٫۷٪ روی مواردی که مطمئن بود. انتخاب کارشناس ۹۶٫۷٪ مناسب در برابر ۹۴٫۲٪ برای دیسپچر انسانی. هنوز فقط پیشنهاد می‌دهد و چیزی را تغییر نمی‌دهد.",
  ["بک‌تست ۳٬۳۹۷ تیکت", "۶۶ تست", "$۰ هزینه"])
P["ap"] = proj("ترمیم خودکار اکسس‌پوینت وایرلس", "فعال", "badge-live",
  "هر قطعی اکسس‌پوینت یک تیکت و یک مراجعه‌ی فنی بود.",
  "PRTG قطعی را می‌فهمد، اسکریپت سوییچ و پورت را پیدا می‌کند، فقط پورت‌های تأییدشده‌ی AP را با PoE و ریست اینترفیس بالا می‌آورد، با پینگ تأیید می‌کند و گزارش ایمیل می‌دهد.",
  "بیش از ۱۵۰ اکسس‌پوینت در ۲ سایت بدون دخالت انسان برگشته. قفل‌ها: هرگز روی ترانک و اپلینک نه، فاصله‌ی ۶۰ دقیقه بین دو اجرا.",
  ["+۱۵۰ ترمیم خودکار", "PRTG · Python · Netmiko"])
P["disc"] = proj("کشف فرصت‌های اتوماسیون با داده", "تحویل‌شده", "badge-done",
  "معلوم نبود وقت تیم صرف چه کارهایی می‌شود و کدام را می‌شود خودکار کرد.",
  "خط لوله‌ی کامل: استخراج ۶ ماه تیکت از API، ذخیره در DuckDB، دسته‌بندی با LLM، امتیازدهی هر نوع کار بر اساس «تلاش × قابلیت اتوماسیون» و گزارش فارسی و انگلیسی.",
  "گزارش مورد تأیید مدیریت شد و نقشه‌ی راه اتوماسیون ساخت. ۱۳ مدل مقایسه شد تا ارزان‌ترین مدل با دقت کافی انتخاب شود.",
  ["۱۶٬۰۳۲ تیکت", "دقت ۸۹٫۹٪", "کل هزینه AI: ۴٫۲ دلار", "۳۷۵ تست"])
P["port"] = small("پنل خودخدمتی پورت سوییچ", "فعال", "badge-live",
  "یک‌سال نگهداری و توسعه. فهرست سوییچ‌ها از NetBox، وضعیت و فرمان پورت با SSH، ورود با AD، لاگ ممیزی هر عملیات و اجرا با Docker پشت HTTPS.",
  "۶٬۰۲۱ عملیات پورت روی ۱۳۱ سوییچ در ۲۹ سایت")
P["cfg"] = small("تولید کانفیگ سوییچ Cisco", "تحویل‌شده", "badge-done",
  "پنل آفلاین که کانفیگ کامل IOS می‌سازد، ورودی‌ها (IP، ماسک، گیت‌وی، تداخل پورت) را قبل از ساخت بررسی می‌کند و خروجی را خط‌به‌خط با کانفیگ واقعی مقایسه می‌کند. به سوییچ وصل نمی‌شود.",
  "۷ پروفایل استخراج‌شده از مقایسه‌ی ۱۶ سوییچ واقعی")
P["aud"] = small("ممیز خودکار نقشه‌ی AP به پورت", "فعال", "badge-live",
  "هر ۱۰ روز به همه‌ی سوییچ‌ها وصل می‌شود، با CDP/LLDP نقشه را مقایسه می‌کند، تغییرها را دسته‌بندی می‌کند (جدید، جابه‌جا، حذف‌شده) و بعد از اعتبارسنجی با بکاپ در PRTG اعمال می‌کند.",
  "حدود ۴۰۵ اکسس‌پوینت در ۴ سایت، ۲۰ اجرا")
P["inv"] = small("ممیزی موجودی سوییچ‌ها", "تحویل‌شده", "badge-done",
  "مقایسه‌ی فایل موجودی، NetBox و اطلاعات زنده‌ی ۳۴۹ سوییچ با SSH فقط‌خواندنی. مغایرت‌ها شناسایی و گزارش شد.",
  "۵۷ مغایرت سریال · ۱۲ IP تکراری · ۹۴ سوییچ پایان پشتیبانی")
P["prn"] = small("نصب خودکار چاپگر برای کاربران", "فعال", "badge-live",
  "کشف چاپگرها از جدول سوییچ‌های طبقات و ساخت بسته‌ی نصب برای ویندوز و مک از پورتال خودخدمتی. فهرست و ممیزی روزانه خودکار است.",
  "حدود ۴۰ چاپگر کشف‌شده در ۵ طبقه")
P["play"] = small("راهنمای مهندسی با AI", "تحویل‌شده", "badge-done",
  "قوانین و قفل‌های نصب‌شدنی برای استفاده‌ی امن از ایجنت‌های کدنویسی روی زیرساخت واقعی: اول فقط‌خواندنی، تأیید قبل از تغییر، سقف هزینه و حفاظت از رمزها.",
  "بازبینی توسط ۵ بازبین مستقل، ۶۰ ایراد برطرف شد")

SITES = '''<div class="grid g3">
<article class="case"><img src="{r}assets/img/marjandokht-cover.webp" width="720" height="720" alt="نمونه‌ای از آثار نقاشی در سایت هنرمند" loading="lazy" decoding="async"><div class="case-body"><span class="badge badge-done">تحویل‌شده</span><h3 style="margin-top:6px">مرجان‌دخت، سایت هنرمند</h3><p>معرفی و نمایش آثار یک هنرمند مستقل با فهرست آثار قابل ویرایش و سفارش از طریق واتس‌اپ.</p><div class="tags"><span>نمایشگاه آثار</span><span>پنل ویرایش</span><span>نسخه‌ی سریع</span></div><a class="visit" href="https://marjandokht.atremandegar.workers.dev/" target="_blank" rel="noopener">مشاهده‌ی سایت ←</a></div></article>
<article class="case"><div class="case-art art-1" aria-hidden="true">عطر</div><div class="case-body"><span class="badge badge-done">تحویل‌شده</span><h3 style="margin-top:6px">عطر ماندگار، فروشگاه عطر</h3><p>فروشگاه با دسته‌بندی، جست‌وجو، سبد خرید، انتخاب حجم (۱۵ تا ۱۰۰ میلی‌لیتر) و پنل مدیریت محصول.</p><div class="tags"><span>سبد خرید</span><span>انتخاب حجم</span><span>پنل محصول</span></div><a class="visit" href="https://miiiladiii.github.io/atr-shop/" target="_blank" rel="noopener">مشاهده‌ی سایت ←</a></div></article>
<article class="case"><div class="case-art art-3" aria-hidden="true">حقوق</div><div class="case-body"><span class="badge badge-done">تحویل‌شده</span><h3 style="margin-top:6px">سایت وکیل پایه یک دادگستری</h3><p>سایت معرفی و دریافت مشاوره‌ی حقوقی با معرفی زمینه‌های کاری و راه‌های تماس.</p><div class="tags"><span>سایت معرفی</span><span>روان روی گوشی</span><span>سریع</span></div><a class="visit" href="https://hamideh-shiri.atremandegar.workers.dev" target="_blank" rel="noopener">مشاهده‌ی سایت ←</a></div></article>
</div>'''

# ---------------- services ----------------
SERV = {
 "web": dict(
   slug="web-design", short="طراحی سایت و فروشگاه", icon="☁",
   need="می‌خواهم سایت یا فروشگاه اینترنتی داشته باشم",
   h1="طراحی سایت و فروشگاه اینترنتی، فارسی، سریع و روان روی گوشی",
   title="طراحی سایت و فروشگاه اینترنتی | میلاد شیخ",
   desc="طراحی سایت معرفی، نمونه‌کار و فروشگاه اینترنتی فارسی، سبک و سریع حتی با اینترنت ضعیف، با پنل ساده برای ویرایش محتوا. نمونه‌کار واقعی.",
   lead="سایتی که روی موبایل و اینترنت ضعیف هم کامل و سریع باز شود، قابل ویرایش توسط خودتان باشد و در گوگل دیده شود.",
   who=["هنرمند، وکیل، پزشک و فریلنسر که نیاز به سایت معرفی و اعتبار دارند","فروشگاه کوچک که می‌خواهد فهرست محصول و سفارش آنلاین داشته باشد","کسب‌وکاری که فقط شبکه‌ی اجتماعی دارد و سایت مستقل می‌خواهد"],
   does=["طراحی ریسپانسیو (موبایل اول) به فارسی و راست‌به‌چپ","فروشگاه با دسته‌بندی، جست‌وجو، سبد خرید و انتخاب مشخصات","پنل ساده برای ویرایش محصول و محتوا بدون دانش فنی","سفارش یا تماس از واتس‌اپ و تلگرام","ساختار مناسب موتور جستجو: عنوان و توضیح هر صفحه، نقشه‌ی سایت، سرعت بالا","حجم کم و بدون فونت و کتابخانه‌ی خارجی تا با اینترنت کند هم کامل باز شود"],
   proofs=[SITES], proof_title="سایت‌هایی که ساخته‌ام",
   faq=[("ساخت یک سایت چقدر طول می‌کشد؟","سایت معرفی معمولاً چند روز تا دو هفته است. فروشگاه بسته به تعداد محصول و امکانات زمان بیشتری می‌برد. زمان دقیق قبل از شروع گفته می‌شود."),("بعد از تحویل خودم می‌توانم محتوا را عوض کنم؟","بله. پنل ساده‌ای برای ویرایش محصول و متن می‌گذارم و نحوه‌ی استفاده را یاد می‌دهم."),("سایت در گوگل دیده می‌شود؟","ساختار فنی و صفحه‌ها را طوری می‌سازم که گوگل خوب بخواند. جایگاه نهایی به محتوا، رقابت و زمان بستگی دارد و قول رتبه‌ی مشخص نمی‌دهم."),("هزینه‌ی دامنه و هاست جداست؟","بله. دامنه و میزبانی هزینه‌ی جدا دارد. من کمک می‌کنم گزینه‌ی مناسب و کم‌هزینه را انتخاب کنید.")]),
 "automation": dict(
   slug="automation", short="اتوماسیون کارهای تکراری و IT", icon="⚙",
   need="کارهای تکراری تیم ما زیاد است",
   h1="اتوماسیون فرایندهای تکراری IT، پشتیبانی و سرویس‌دسک",
   title="اتوماسیون فرایندها و سرویس‌دسک با هوش مصنوعی | میلاد شیخ",
   desc="اتوماسیون کارهای تکراری پشتیبانی و IT: ربات پاسخ به تیکت، تخصیص خودکار، تحلیل داده و گزارش، با هوش مصنوعی و تست روی داده‌ی واقعی. نمونه‌کار با اعداد.",
   lead="اگر تیم شما هر روز همان درخواست‌ها را دستی جواب می‌دهد، آن را اندازه می‌گیرم و بخش قابل‌خودکارشدنش را به سامانه‌ای امن و تست‌شده می‌سپارم.",
   who=["تیم پشتیبانی یا IT که تیکت‌های تکراری زیاد دارد","مدیری که می‌خواهد بداند وقت تیم صرف چه کارهایی می‌شود","شرکتی که می‌خواهد هوش مصنوعی را امن وارد کار کند"],
   does=["تحلیل داده‌ی تیکت‌ها و رتبه‌بندی کارها بر اساس صرفه","ربات پاسخ به درخواست‌های تکراری (مثل ریست رمز) با کنترل انسانی","تخصیص خودکار تیکت به تیم و فرد مناسب با تقسیم عادلانه‌ی بار","دسته‌بندی متن فارسی با هوش مصنوعی و سنجش دقت","گزارش خودکار برای مدیریت، به فارسی و انگلیسی","قوانین و قفل‌های استفاده‌ی امن از AI: سقف هزینه، تأیید انسانی، حفاظت اطلاعات"],
   proofs=["pw","disc","play"], proof_title="نمونه‌ها",
   faq=[("اول چه کاری انجام می‌دهید؟","با داده‌ی واقعی می‌سنجم کدام کار بیشترین صرفه را دارد و قابل خودکارشدن است. بعد ساخت را از کوچک‌ترین بخش مطمئن شروع می‌کنم."),("ربات اشتباه نمی‌کند؟","هیچ سامانه‌ای کامل نیست. برای همین اول در حالت سایه فقط پیشنهاد می‌دهد، سقف و کلید خاموش‌کردن دارد، و اگر مطمئن نباشد کار به یک انسان می‌رسد."),("با کدام سیستم‌ها کار می‌کنید؟","نمونه‌هایم با ManageEngine ServiceDesk Plus، Active Directory، PRTG و NetBox است. سیستم‌های دیگر با API معمولاً قابل اتصال هستند."),("هزینه‌ی هوش مصنوعی زیاد نیست؟","در یکی از پروژه‌ها کل هزینه‌ی AI برای ۱۰ هزار تیکت ۴٫۲ دلار بود، چون چند مدل را مقایسه کردم و ارزان‌ترین مدل کافی را انتخاب کردم.")]),
 "tools": dict(
   slug="internal-tools", short="پنل و ابزار داخلی", icon="⌂",
   need="پنل یا ابزار داخلی لازم داریم",
   h1="ساخت پنل وب و ابزار داخلی فارسی برای سازمان",
   title="ساخت پنل و ابزار داخلی سازمانی | میلاد شیخ",
   desc="ساخت پنل وب فارسی و ابزار داخلی با ورود از Active Directory، لاگ ممیزی، Docker و تست خودکار. نمونه‌کار: پنل پورت سوییچ و تولید کانفیگ.",
   lead="کارهایی که الان با اکسل، اسکریپت پراکنده یا درخواست به یک نفر انجام می‌شود را به یک پنل ساده، امن و ردیابی‌پذیر تبدیل می‌کنم.",
   who=["سازمانی که کارهای تخصصی را باید هر بار به یک نفر بسپارد","تیم شبکه یا IT که می‌خواهد کار تکراری را به دیگران بدهد بدون ریسک","شرکتی که فرم و گزارش دستی زیاد دارد"],
   does=["پنل وب فارسی و روان روی گوشی با Flask","ورود با Active Directory یا LDAP و دسترسی بر اساس گروه","لاگ ممیزی کامل: چه کسی، چه زمانی، چه کاری","اجرا با Docker و systemd روی سرور خودتان","اعتبارسنجی ورودی‌ها قبل از اجرای هر عملیات","تست خودکار، مستندات و دستور بازگشت"],
   proofs=["port","cfg","prn"], proof_title="نمونه‌ها",
   faq=[("اطلاعات ما بیرون می‌رود؟","نه. پنل‌ها را برای اجرا روی سرور خودتان می‌سازم. رمز و کلید در کد و لاگ نمی‌ماند."),("کاربران با چه حسابی وارد می‌شوند؟","معمولاً با همان حساب سازمانی (AD/LDAP) و محدود به یک گروه مشخص."),("بعدا قابل تغییر است؟","بله. کد تمیز و تست‌دار است و مستندات تحویل می‌شود تا نگهداری ساده باشد.")]),
 "network": dict(
   slug="network", short="شبکه و مانیتورینگ", icon="⇄",
   need="شبکه مشکل دارد یا مانیتورینگ می‌خواهیم",
   h1="خدمات شبکه و مانیتورینگ: Cisco، MikroTik، وایرلس و PRTG",
   title="خدمات شبکه، وایرلس و مانیتورینگ PRTG | میلاد شیخ",
   desc="مشاوره و اجرای شبکه: سوییچ Cisco، MikroTik، وایرلس، لینک نقطه‌به‌نقطه، مانیتورینگ PRTG و سیستم‌های خودترمیم‌شونده. بیش از ۸ سال تجربه‌ی میدانی.",
   lead="از نصب دکل و کانفیگ سوییچ تا سیستمی که اکسس‌پوینت خراب را خودش بالا می‌آورد. تجربه‌ی میدانی و اتوماسیون کنار هم.",
   who=["شرکتی با چند سایت و تعداد زیادی سوییچ و اکسس‌پوینت","تیمی که مانیتورینگ دارد ولی هشدار زیاد و بی‌فایده می‌گیرد","کسی که موجودی و مستندات شبکه‌اش با واقعیت نمی‌خواند"],
   does=["کانفیگ و عیب‌یابی سوییچ Cisco: VLAN، STP، PoE","وایرلس و لینک بی‌سیم نقطه‌به‌نقطه با MikroTik و UBNT","راه‌اندازی و بهبود مانیتورینگ با PRTG","ترمیم خودکار تجهیزات با قفل‌های ایمنی","ممیزی موجودی: مقایسه‌ی فایل، NetBox و وضعیت زنده","مستندسازی و نقشه‌ی اتصال AP به پورت"],
   proofs=["ap","aud","inv","cfg"], proof_title="نمونه‌ها",
   faq=[("شبکه‌ی ما را قبل از تغییر بررسی می‌کنید؟","بله. اول فقط‌خواندنی بررسی می‌کنم و گزارش می‌دهم. هر تغییر با تأیید شما و قفل ایمنی انجام می‌شود."),("چه برندهایی؟","تجربه‌ی اصلی من با Cisco، MikroTik و UBNT است."),("کار حضوری هم هست؟","بیشتر کارها از راه دور و روی سرور یا تجهیزات شما انجام می‌شود. اجرای حضوری را هنگام قیمت‌گذاری درباره‌اش صحبت می‌کنیم.")]),
}
ORDER = ["web", "automation", "tools", "network"]


ROI = """<section id="calculator"><div class="wrap"><span class="kicker">ماشین‌حساب</span><h2>اتوماسیون چقدر وقت شما را آزاد می‌کند؟</h2>
<p class="intro">عددهای تقریبی خودتان را وارد کنید. نتیجه فقط یک تخمین اولیه است و در بررسی دقیق، با داده‌ی واقعی سنجیده می‌شود.</p>
<form id="roi" class="tool-box" onsubmit="return false"><div>
<label for="roi-n">تعداد درخواست یا کار تکراری در ماه</label><input id="roi-n" type="number" min="0" value="300">
<label for="roi-m">زمان هر کار (دقیقه)</label><input id="roi-m" type="number" min="0" value="10">
<label for="roi-p">چند درصد آن قابل خودکارشدن است؟ <span id="roi-pv"></span></label><input id="roi-p" type="range" min="10" max="90" step="5" value="40">
<label for="roi-c">هزینه‌ی هر ساعت کار (تومان، اختیاری)</label><input id="roi-c" type="number" min="0" value="0"></div>
<div class="out-big"><div><span>ساعت آزادشده در ماه</span><strong id="roi-h">0</strong></div><div><span>در سال</span><strong id="roi-y">0</strong></div><div><span>ارزش تقریبی سالانه</span><strong id="roi-t">0</strong></div>
<a class="btn" style="text-align:center;margin-top:8px" href="#contact">می‌خواهم دقیق‌تر بسنجید</a></div></form></div></section>"""

DEMO = """<section id="demo-sec" class="band"><div class="wrap"><span class="kicker">نمونه‌ی زنده</span><h2>دسته‌بندی تیکت را امتحان کنید</h2>
<p class="intro">متن یک درخواست پشتیبانی را بنویسید تا ببینید سامانه چطور آن را دسته‌بندی می‌کند. این نسخه‌ی ساده‌ی نمایشی است. سامانه‌ی واقعی من با مدل‌های هوش مصنوعی و روی داده‌ی سازمان شما آموزش و سنجیده می‌شود.</p>
<div id="demo" class="tool-box"><div><label for="demo-t">متن درخواست</label><textarea id="demo-t" rows="4" placeholder="مثلاً: رمز ویندوزم منقضی شده و نمی‌توانم وارد شوم"></textarea>
<div class="exs"><button type="button" data-ex="رمز ویندوزم منقضی شده و نمی‌توانم وارد شوم">رمز</button><button type="button" data-ex="پرینتر طبقه سوم را اضافه کنید">چاپگر</button><button type="button" data-ex="اینترنت اتاق جلسه قطع است">شبکه</button><button type="button" data-ex="لطفاً آفیس روی سیستم من نصب شود">نصب نرم‌افزار</button></div></div>
<div><b>نتیجه</b><div class="demo-out" aria-live="polite"></div></div></div></div></section>"""


AUTO_MAP = [
 ("پشتیبانی و تیکت","پاسخ به درخواست‌های تکراری، دسته‌بندی، ارجاع به فرد درست، گزارش هفتگی"),
 ("شبکه و سرور","رفع خودکار قطعی، بررسی دوره‌ای تجهیزات، بکاپ، هشدار هوشمند"),
 ("کاربران و دسترسی","ساخت و غیرفعال‌سازی حساب، بازیابی رمز، گزارش دسترسی‌ها"),
 ("گزارش و داده","جمع‌آوری از چند منبع، تمیزکاری، گزارش و داشبورد خودکار"),
 ("فرم، اکسل و فایل","تبدیل کار دستی با اکسل و فایل به یک پنل ساده"),
 ("ایمیل و پیام","ارسال خودکار یادآوری، اعلان و گزارش به ایمیل یا پیام‌رسان"),
 ("فروش و سفارش","ثبت سفارش، اعلان به مسئول، به‌روزرسانی موجودی و فهرست"),
 ("هر کار قاعده‌مند دیگر","اگر مراحلش مشخص است و هر بار تکرار می‌شود، می‌شود خودکارش کرد"),
]
def auto_map_html(r, n=None):
    return '<div class="amap">' + "".join(f'<div><b>{t}</b><span>{d}</span></div>' for t, d in AUTO_MAP[:n]) + '</div>'

SEGMENTS = [
 ("هنرمند، عکاس و طراح","نمایش زیبای آثار، پنل برای افزودن اثر جدید، سفارش از واتس‌اپ","نمونه: سایت هنرمند"),
 ("وکیل، پزشک و مشاور","سایت معرفی معتبر، زمینه‌های کاری، راه‌های تماس و دریافت مشاوره","نمونه: سایت وکیل"),
 ("فروشگاه","دسته‌بندی، جست‌وجو، سبد خرید، انتخاب مشخصات و پنل مدیریت محصول","نمونه: فروشگاه عطر"),
 ("شرکت و کسب‌وکار","معرفی خدمات، نمونه‌کار، تماس و اعتمادسازی برای مشتری"," "),
 ("فریلنسر و تیم کوچک","رزومه و نمونه‌کار آنلاین که مشتری را به تماس برساند"," "),
]
def seg_html(n=None):
    return '<div class="grid g3">' + "".join(f'<article class="card"><h3>{a}</h3><p>{b}</p>' + (f'<p class="result">{c}</p>' if c.strip() else '') + '</article>' for a, b, c in SEGMENTS[:n]) + '</div>'



WHY_SEC = ('<section id="why"><div class="wrap"><span class="kicker">چرا ما</span><h2>چرا سایت‌تان را به ما بسپارید؟</h2>'
'<p class="intro">سایتی می‌گیرید که طبق استانداردهای روز ساخته شده، به شبکه‌های اجتماعی و پیام‌رسان‌هایتان وصل است، و خودتان بدون هیچ دانش فنی اداره‌اش می‌کنید.</p>'
'<div class="grid g3">'
'<article class="card"><div class="ico">✓</div><h3>طبق استاندارد روز</h3><p>سریع، امن، روان روی گوشی و آماده‌ی دیده‌شدن در گوگل. از همان روز اول درست ساخته می‌شود.</p></article>'
'<article class="card"><div class="ico">⇄</div><h3>وصل به اینستاگرام، تلگرام و واتس‌اپ</h3><p>پست اینستاگرام روی سایت می‌آید و درخواست مشتری مستقیم به پیام‌رسان شما می‌رسد.</p></article>'
'<article class="card"><div class="ico">☺</div><h3>مدیریت ساده، بدون دانش فنی</h3><p>محتوا را خودتان عوض می‌کنید، مثل فرستادن یک پیام. لازم نیست برنامه‌نویس باشید.</p></article>'
'<article class="card"><div class="ico">∞</div><h3>بدون هزینه‌ی نگهداری</h3><p>سایت طوری ساخته می‌شود که برای نگه‌داری‌اش ماه‌به‌ماه پول ندهید.</p></article>'
'<article class="card"><div class="ico">⚙</div><h3>کار تکراری‌تان خودکار می‌شود</h3><p>سفارش، فرم و گزارش خودشان انجام می‌شوند و وقت شما آزاد می‌ماند.</p></article>'
'<article class="card"><div class="ico">◎</div><h3>اول نتیجه، بعد هزینه</h3><p>اول نمونه را می‌بینید، بعد درباره‌ی هزینه صحبت می‌کنیم.</p></article></div></div></section>')
JOBS = ["فریلنسر","مغازه‌دار","وکیل","پزشک و کلینیک","فروشگاه آنلاین","هنرمند و عکاس","کافه و رستوران","آموزشگاه و مدرس","شرکت و اداره","آرایشگاه و سالن","پیمانکار و صنعتگر","املاک و مشاور"]
JOBS_SEC = ('<section id="jobs" class="jobsec"><div class="wrap"><span class="kicker kd">برای هر کسب‌وکار</span><h2>هر کاری که دارید، سایت و سیستم خودکارش را می‌شود ساخت</h2>'
'<p class="intro" style="color:#cfe8fb">چه آزاد کار کنید، چه مغازه داشته باشید، چه در اداره و شرکت باشید.</p></div>'
'<div class="ribbon jobrib" aria-hidden="true"><div class="rtrack">' + "".join("<span>"+x+"</span>" for x in JOBS*2) + '</div></div>'
'<div class="wrap"><ul class="chips jobchips">' + "".join("<li>"+x+"</li>" for x in JOBS) + '</ul></div></section>')
LATE_SEC = ('<section id="late"><div class="wrap"><span class="kicker">چرا الان</span><h2>هر ماه تأخیر، یک قدم عقب‌ماندن است</h2>'
'<div class="grid g3">'
'<article class="card"><h3>مشتری اول در گوگل و اینستاگرام می‌گردد</h3><p>اگر سایت و حضور درستی نداشته باشید، سراغ رقیبی می‌رود که دارد.</p></article>'
'<article class="card"><h3>رقیب‌ها دارند خودکار می‌کنند</h3><p>کسی که جواب مشتری را فوری می‌دهد و کارهایش را خودکار کرده، سریع‌تر جلو می‌رود.</p></article>'
'<article class="card"><h3>وقت شما برنمی‌گردد</h3><p>هر روز که کار تکراری را دستی انجام دهید، ساعت‌هایی از دست می‌رود که جبران‌شدنی نیست.</p></article></div>'
'<p class="late-end">فناوری منتظر کسی نمی‌ماند. امروز شروع کنید؛ اولین بررسی و نمونه با ماست.</p>'
'<div class="cta"><a class="btn btn-big" href="#contact">همین امروز شروع کنیم</a></div></div></section>')

SPECIAL = [
 ("◉","اتصال سایت به اینستاگرام","پست‌های صفحه‌ی اینستاگرامتان خودکار روی سایت می‌آید یا به محصولات فروشگاه تبدیل می‌شود. دیگر هر چیز را دوبار ثبت نمی‌کنید."),
 ("✉","ربات مناسب کار شما","ربات برای بله، ایتا، تلگرام یا واتس‌اپ که سفارش بگیرد، سوال‌ها را جواب بدهد، یادآوری بفرستد یا گزارش بدهد. متناسب با فعالیت خودتان طراحی می‌شود."),
 ("⇄","اتصال سایت به سیستم‌های شما","سایت یا فروشگاه را به حسابداری، CRM، اکسل یا هر سیستمی با API وصل می‌کنم تا اطلاعات خودکار جابه‌جا شود."),
 ("✦","اطلاع فوری به شما","هر سفارش، فرم یا درخواست جدید همان لحظه به پیام‌رسان یا ایمیل شما می‌رسد، بدون سر زدن به پنل."),
 ("▦","گزارش خودکار","فروش، موجودی یا کار روزانه‌تان هر صبح خودکار جمع و برایتان فرستاده می‌شود."),
 ("⚙","پنل مدیریت اختصاصی","پنل ساده‌ای که فقط کارهای شما را دارد: محصول، سفارش، مشتری و گزارش، با ورود امن."),
]
def special_html():
    return '<div class="grid g3">' + "".join(f'<article class="card"><div class="ico">{i}</div><h3>{t}</h3><p>{d}</p></article>' for i, t, d in SPECIAL) + '</div>'
SPECIAL_SEC = '<section id="special" class="band"><div class="wrap"><span class="kicker">کارهایی که کمتر کسی می‌داند</span><h2>پشت سایت چه کارهایی می‌شود کرد؟</h2><p class="intro">سایت فقط یک ویترین نیست. می‌شود آن را به اینستاگرام، پیام‌رسان و سیستم‌های کاری‌تان وصل کرد تا کارها خودشان انجام شوند.</p>' + special_html() + '<div class="cta"><a class="btn" href="#contact">این را برای کار من بسازید</a></div></div></section>'



# ---------------- instagram feed (synced by tools/sync_instagram.py) ----------------
import html as _h
_FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
def _load_ig():
    try:
        d = json.load(open(os.path.join(OUT, "data", "posts.json"), encoding="utf-8"))
        c = json.load(open(os.path.join(OUT, "data", "instagram.json"), encoding="utf-8"))
    except Exception:
        return [], {}, {}
    show = (not d.get("demo")) or ("--demo" in sys.argv)
    return (d.get("posts", []) if show else []), c, d
IG_POSTS, IG_CFG, IG_DATA = _load_ig()
IG_USER = IG_DATA.get("account", {}).get("username") or IG_CFG.get("instagram_username", "")
_e = lambda x: _h.escape(str(x), quote=True)

def ig_card(p, r, feat=False):
    imgs = [r + i for i in p["images"]]; cap = (p.get("caption", "") or "").strip()
    lines = [x.strip() for x in cap.split("\n") if x.strip()]
    title = lines[0] if lines else "نمونه‌ی جدید"
    if len(title) > 80: title = title[:78].rstrip() + "…"
    body = " ".join(lines[1:]) if len(lines) > 1 else ""
    if len(body) > 140: body = body[:138].rstrip() + "…"
    badge = f'<span class="ig-multi">❐ {str(len(imgs)).translate(_FA)}</span>' if len(imgs) > 1 else ""
    tg = "".join(f"<i>#{_e(t)}</i>" for t in p.get("tags", [])[:3])
    d = fa_date(p["timestamp"])
    cls = "igc feat" if feat else "igc"
    return (f'<article class="{cls}" data-tags="{_e("|".join(p.get("tags", [])))}" data-images="{_e(json.dumps(imgs))}" data-caption="{_e(cap)}" data-date="{_e(d)}" '
            f'data-link="{_e(p["permalink"])}" tabindex="0" role="button" aria-label="{_e(title)}"><div class="ig-ph"><img src="{_e(imgs[0])}" alt="{_e(title)}" width="720" height="540" loading="lazy" decoding="async">{badge}</div>'
            f'<div class="ig-body"><span class="ig-date">{_e(d)}</span><h3>{_e(title)}</h3>' + (f'<p>{_e(body)}</p>' if body else '') +
            f'<div class="ig-meta">{tg}<span class="ig-go">مشاهده ←</span></div></div></article>')

IG_LB = ('<div class="iglb" id="iglb" hidden role="dialog" aria-modal="true" aria-label="نمایش پست"><div class="iglb-card"><button class="iglb-x" aria-label="بستن">✕</button>'
         '<div class="iglb-img"><button class="iglb-n ignx" aria-label="بعدی">‹</button><img id="iglb-i" alt=""><button class="iglb-n igpv" aria-label="قبلی">›</button><span class="iglb-c" id="iglb-c"></span></div>'
         '<div class="iglb-tx"><p id="iglb-cap"></p><span id="iglb-d"></span><div class="iglb-a"><a class="btn" id="iglb-wa" target="_blank" rel="noopener">سوال در واتس‌اپ</a><a class="btn btn-ghost" id="iglb-ig" target="_blank" rel="noopener">دیدن در اینستاگرام</a></div></div></div></div>')

def ig_home(r=""):
    if not IG_POSTS: return ""
    ig = f'<a class="btn btn-ghost" href="https://instagram.com/{_e(IG_USER)}" target="_blank" rel="noopener">صفحه‌ی اینستاگرام</a>' if IG_USER else ""
    demo = '<p class="ig-demo">نمونه‌ی پیش‌نمایش: پست‌های واقعی بعد از اتصال اینستاگرام جایگزین می‌شود.</p>' if IG_DATA.get("demo") else ""
    return ('<section id="instagram" class="band"><div class="wrap"><span class="kicker">اینستاگرام</span><h2>تازه‌ترین کارها</h2>'
            '<p class="intro">هر کاری که منتشر می‌شود، چند لحظه بعد همین‌جا هم نمایش داده می‌شود. این بخش خودش به‌روز می‌شود.</p>' + demo +
            '<div class="ig-grid ig-home">' + "".join(ig_card(p, r, i == 0) for i, p in enumerate(IG_POSTS[:7])) + '</div>'
            f'<div class="cta"><a class="btn" href="{r}instagram/index.html">همه‌ی پست‌ها</a>{ig}</div></div></section>' + IG_LB)

# ---------------- flow diagram (Instagram -> site -> Telegram...) ----------------
def _ico(kind, x, y):
    # draws an icon centered at x,y (about 44px)
    if kind == "ig":
        return f'<g transform="translate({x},{y})"><defs><linearGradient id="igg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#feda75"/><stop offset=".4" stop-color="#fa7e1e"/><stop offset=".7" stop-color="#d62976"/><stop offset="1" stop-color="#4f5bd5"/></linearGradient></defs><rect x="-22" y="-22" width="44" height="44" rx="12" fill="url(#igg)"/><rect x="-12" y="-12" width="24" height="24" rx="7" fill="none" stroke="#fff" stroke-width="2.4"/><circle r="5.5" fill="none" stroke="#fff" stroke-width="2.4"/><circle cx="8" cy="-8" r="1.7" fill="#fff"/></g>'
    if kind == "tg":
        return f'<g transform="translate({x},{y})"><circle r="22" fill="#229ED9"/><polygon points="-12,0 12,-9 6,11 0,3 -4,8 -3,1" fill="#fff"/><polygon points="-12,0 12,-9 -3,1" fill="#cfe9f7"/></g>'
    if kind == "wa":
        return f'<g transform="translate({x},{y})"><circle r="22" fill="#25D366"/><path d="M-10,12 L-8,5 A11,11 0 1 1 -3,10 Z" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/><path d="M-4,-3 q2,6 8,8" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></g>'
    if kind == "ml":
        return f'<g transform="translate({x},{y})"><rect x="-22" y="-22" width="44" height="44" rx="12" fill="#f59e0b"/><rect x="-13" y="-8" width="26" height="17" rx="3" fill="#fff"/><polyline points="-13,-8 0,3 13,-8" fill="none" stroke="#f59e0b" stroke-width="2.2"/></g>'
    if kind == "xl":
        return f'<g transform="translate({x},{y})"><rect x="-22" y="-22" width="44" height="44" rx="12" fill="#16a34a"/><path d="M-9,-9 L9,9 M9,-9 L-9,9" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/></g>'
    return ""

def flow_svg_desktop():
    outs = [("tg", 60, "تلگرام", "سفارش جدید"), ("wa", 160, "واتس‌اپ", "پیام به مشتری"), ("ml", 260, "ایمیل", "اعلان به شما"), ("xl", 360, "اکسل و گزارش", "ثبت خودکار")]
    p = '<svg class="flow-svg fd" viewBox="0 0 920 420" role="img" aria-label="پست اینستاگرام به‌صورت خودکار روی سایت می‌آید و سفارش‌ها به تلگرام، واتس‌اپ، ایمیل و اکسل می‌رسد">'
    p += '<defs><linearGradient id="fl" x1="0" x2="1"><stop offset="0" stop-color="#38bdf8"/><stop offset="1" stop-color="#818cf8"/></linearGradient></defs>'
    # paths
    paths = [("M740,210 L572,210", "ig")]
    for i, (k, yc, n, l) in enumerate(outs):
        paths.append((f"M348,210 C290,210 280,{yc} 214,{yc}", k))
    for d, k in paths:
        p += f'<path d="{d}" fill="none" stroke="rgba(125,211,252,.35)" stroke-width="2.5" stroke-dasharray="6 7"><animate attributeName="stroke-dashoffset" from="26" to="0" dur="1.6s" repeatCount="indefinite"/></path>'
    # moving dots
    p += f'<circle r="6" fill="#fff"><animateMotion dur="2.4s" repeatCount="indefinite" path="{paths[0][0]}"/></circle>'
    for i, (d, k) in enumerate(paths[1:]):
        p += f'<circle r="6" fill="#7dd3fc"><animateMotion dur="2.6s" begin="{0.6+i*0.5}s" repeatCount="indefinite" path="{d}"/></circle>'
    # Instagram node
    p += '<g><rect x="740" y="150" width="150" height="120" rx="18" class="fn"/>' + _ico("ig", 815, 195) + '<text x="815" y="242" class="ft">اینستاگرام</text><text x="815" y="260" class="fs">پست جدید</text></g>'
    # site node
    p += '<g class="site"><circle cx="460" cy="210" r="108" fill="rgba(56,189,248,.14)"><animate attributeName="r" values="100;118;100" dur="3s" repeatCount="indefinite"/></circle>'
    p += '<rect x="348" y="120" width="224" height="180" rx="16" fill="rgba(255,255,255,.95)" stroke="#7dd3fc" stroke-width="2"/><rect x="348" y="120" width="224" height="30" rx="16" fill="#0369a1"/><rect x="348" y="136" width="224" height="14" fill="#0369a1"/>'
    p += '<circle cx="366" cy="135" r="4" fill="#fca5a5"/><circle cx="380" cy="135" r="4" fill="#fde68a"/><circle cx="394" cy="135" r="4" fill="#86efac"/>'
    p += '<rect x="364" y="162" width="92" height="62" rx="8" fill="#e0f2fe"/><rect x="468" y="162" width="88" height="10" rx="5" fill="#bae6fd"/><rect x="468" y="180" width="70" height="8" rx="4" fill="#e0f2fe"/><rect x="468" y="196" width="80" height="8" rx="4" fill="#e0f2fe"/><rect x="468" y="212" width="46" height="14" rx="7" fill="#0369a1"/>'
    p += '<text x="460" y="262" class="ft dk">سایت شما</text><text x="460" y="282" class="fs dk">محصول جدید خودکار اضافه می‌شود</text>'
    p += '<g transform="translate(556,132)"><g class="gear"><circle r="13" fill="#0c3560" stroke="#7dd3fc" stroke-width="2"/><circle r="5" fill="#7dd3fc"/></g></g></g>'
    # outputs
    for i, (k, yc, n, l) in enumerate(outs):
        p += f'<g><rect x="6" y="{yc-34}" width="208" height="68" rx="16" class="fn"/>' + _ico(k, 40, yc) + f'<text x="138" y="{yc-2}" class="ft">{n}</text><text x="138" y="{yc+17}" class="fs">{l}</text></g>'
    p += '</svg>'
    return p

def flow_svg_mobile():
    outs = [("tg", 48, "تلگرام"), ("wa", 132, "واتس‌اپ"), ("ml", 228, "ایمیل"), ("xl", 312, "اکسل")]
    p = '<svg class="flow-svg fm" viewBox="0 0 360 620" role="img" aria-label="پست اینستاگرام خودکار روی سایت می‌آید و سفارش‌ها به تلگرام، واتس‌اپ، ایمیل و اکسل می‌رسد">'
    ps = [("M180,128 L180,176", "ig")]
    for i, (k, xc, n) in enumerate(outs):
        ps.append((f"M180,372 C180,420 {xc},410 {xc},470", k))
    for d, k in ps:
        p += f'<path d="{d}" fill="none" stroke="rgba(125,211,252,.35)" stroke-width="2.5" stroke-dasharray="6 7"><animate attributeName="stroke-dashoffset" from="26" to="0" dur="1.6s" repeatCount="indefinite"/></path>'
    p += f'<circle r="6" fill="#fff"><animateMotion dur="1.6s" repeatCount="indefinite" path="{ps[0][0]}"/></circle>'
    for i, (d, k) in enumerate(ps[1:]):
        p += f'<circle r="6" fill="#7dd3fc"><animateMotion dur="2.4s" begin="{0.4+i*0.45}s" repeatCount="indefinite" path="{d}"/></circle>'
    p += '<g><rect x="105" y="20" width="150" height="108" rx="18" class="fn"/>' + _ico("ig", 180, 60) + '<text x="180" y="104" class="ft">اینستاگرام</text><text x="180" y="120" class="fs">پست جدید</text></g>'
    p += '<g><circle cx="180" cy="274" r="96" fill="rgba(56,189,248,.14)"><animate attributeName="r" values="88;104;88" dur="3s" repeatCount="indefinite"/></circle><rect x="86" y="176" width="188" height="196" rx="16" fill="rgba(255,255,255,.95)" stroke="#7dd3fc" stroke-width="2"/><rect x="86" y="176" width="188" height="28" rx="16" fill="#0369a1"/><rect x="86" y="190" width="188" height="14" fill="#0369a1"/><circle cx="102" cy="190" r="4" fill="#fca5a5"/><circle cx="116" cy="190" r="4" fill="#fde68a"/><circle cx="130" cy="190" r="4" fill="#86efac"/>'
    p += '<rect x="100" y="216" width="76" height="56" rx="8" fill="#e0f2fe"/><rect x="186" y="216" width="76" height="10" rx="5" fill="#bae6fd"/><rect x="186" y="234" width="60" height="8" rx="4" fill="#e0f2fe"/><rect x="186" y="250" width="68" height="8" rx="4" fill="#e0f2fe"/><rect x="186" y="266" width="40" height="12" rx="6" fill="#0369a1"/>'
    p += '<text x="180" y="318" class="ft dk">سایت شما</text><text x="180" y="338" class="fs dk">محصول جدید خودکار</text><text x="180" y="356" class="fs dk">اضافه می‌شود</text></g>'
    for k, xc, n in outs:
        p += f'<g><rect x="{xc-38}" y="470" width="76" height="92" rx="14" class="fn"/>' + _ico(k, xc, 504) + f'<text x="{xc}" y="548" class="ft sm">{n}</text></g>'
    p += '<text x="180" y="596" class="fs">سفارش، پیام و گزارش خودکار می‌رسد</text></svg>'
    return p.replace('igg','igm')


import math as _m
def _svgi(inner): return f'<svg viewBox="-24 -24 48 48" width="44" height="44" aria-hidden="true">{inner}</svg>'
def _ic2(k):
    if k=="ig": return _svgi('<defs><linearGradient id="igg2" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#feda75"/><stop offset=".4" stop-color="#fa7e1e"/><stop offset=".7" stop-color="#d62976"/><stop offset="1" stop-color="#4f5bd5"/></linearGradient></defs><rect x="-22" y="-22" width="44" height="44" rx="12" fill="url(#igg2)"/><rect x="-12" y="-12" width="24" height="24" rx="7" fill="none" stroke="#fff" stroke-width="2.4"/><circle r="5.5" fill="none" stroke="#fff" stroke-width="2.4"/><circle cx="7.5" cy="-7.5" r="1.6" fill="#fff"/>')
    if k in ("tg","wa","ml","xl"):
        return _svgi(_ico(k,0,0))
    if k=="pay": return _svgi('<rect x="-22" y="-22" width="44" height="44" rx="12" fill="#7c3aed"/><rect x="-13" y="-9" width="26" height="18" rx="3" fill="#fff"/><rect x="-13" y="-4" width="26" height="4" fill="#7c3aed"/><rect x="-9" y="3" width="8" height="3" rx="1" fill="#7c3aed"/>')
    if k=="sms": return _svgi('<rect x="-22" y="-22" width="44" height="44" rx="12" fill="#0ea5e9"/><path d="M-12,-10 h24 v16 h-14 l-6,6 v-6 h-4 z" fill="#fff"/>')
    if k=="acc": return _svgi('<rect x="-22" y="-22" width="44" height="44" rx="12" fill="#e11d48"/><rect x="-11" y="-13" width="22" height="26" rx="3" fill="#fff"/><path d="M-6,-6 h12 M-6,0 h12 M-6,6 h7" stroke="#e11d48" stroke-width="2.4" stroke-linecap="round"/>')
    if k=="cal": return _svgi('<rect x="-22" y="-22" width="44" height="44" rx="12" fill="#14b8a6"/><rect x="-13" y="-11" width="26" height="23" rx="3" fill="#fff"/><rect x="-13" y="-11" width="26" height="7" fill="#0f766e"/><circle cx="-5" cy="3" r="2.4" fill="#14b8a6"/><circle cx="4" cy="3" r="2.4" fill="#14b8a6"/>')
    if k=="site": return _svgi('<rect x="-22" y="-22" width="44" height="44" rx="12" fill="#0369a1"/><rect x="-14" y="-12" width="28" height="24" rx="3" fill="#fff"/><rect x="-14" y="-12" width="28" height="7" fill="#7dd3fc"/><rect x="-10" y="0" width="9" height="8" fill="#bae6fd"/><rect x="2" y="0" width="8" height="3" fill="#bae6fd"/>')
    if k=="any": return _svgi('<rect x="-22" y="-22" width="44" height="44" rx="12" fill="#475569"/><path d="M-9,0 h18 M0,-9 v18" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')
    return ""
CN = [("ig","اینستاگرام","پست و پیام"),("tg","تلگرام","خبر فوری به شما"),("wa","واتس‌اپ","جواب به مشتری"),("ml","ایمیل","نامه و اعلان"),("xl","اکسل","ثبت و گزارش"),("pay","پرداخت آنلاین","پول مشتری"),("sms","پیامک","یادآوری"),("acc","حسابداری","فاکتور خودکار")]
SCEN = [
 ("فروشگاه‌دار","ig","مشتری در اینستاگرام پیام داد","هر سفارش را دستی یادداشت می‌کردم و دیر جواب می‌دادم",
  [("xl","سفارش در اکسل ثبت می‌شود"),("tg","خبر فوری به تلگرام شما می‌رسد"),("acc","فاکتور خودکار ساخته می‌شود"),("wa","جواب برای مشتری فرستاده می‌شود")]),
 ("پزشک و وکیل","site","مشتری از سایت وقت گرفت","تلفنی هماهنگ می‌کردم و تقویم را دستی پر می‌کردم",
  [("cal","وقت در تقویم شما نوشته می‌شود"),("sms","یادآوری برای مشتری فرستاده می‌شود"),("tg","خبر آن به شما می‌رسد"),("xl","پرونده‌اش ثبت می‌شود")]),
 ("کافه و رستوران","wa","مشتری سفارش داد","سفارش‌ها روی کاغذ و گوشی گم می‌شد",
  [("tg","سفارش به آشپزخانه خبر می‌شود"),("pay","پول به‌صورت آنلاین دریافت می‌شود"),("xl","فروش امروز ثبت می‌شود"),("sms","پیامک «سفارش آماده است» می‌رود")]),
 ("فریلنسر و شرکت","site","درخواست پروژه از سایت رسید","هر ایمیل را باز می‌کردم و دستی جواب می‌دادم",
  [("wa","جواب اولیه خودکار فرستاده می‌شود"),("xl","اطلاعات مشتری ذخیره می‌شود"),("cal","جلسه در تقویم گذاشته می‌شود"),("ml","گزارش هفتگی برایتان ایمیل می‌شود")]),
 ("آرایشگاه و آموزشگاه","ig","مشتری وقت خواست","نوبت‌ها را دستی می‌نوشتم و یادآوری می‌کردم",
  [("cal","نوبت رزرو می‌شود"),("sms","قبل از نوبت یادآوری می‌رود"),("pay","بیعانه گرفته می‌شود"),("tg","برنامه‌ی فردا برایتان می‌آید")]),
 ("املاک و پیمانکار","site","کسی فرم سایت را پر کرد","مشتری‌ها لابه‌لای پیام‌ها گم می‌شدند",
  [("tg","مشتری جدید فوری خبر می‌دهد"),("xl","لیست مشتری‌ها خودکار ساخته می‌شود"),("wa","کاتالوگ برایش فرستاده می‌شود"),("ml","دو روز بعد پیگیری می‌رود")]),
]
def connect_sec():
    tabs = "".join(f'<button type="button" class="sc-tab{" on" if i==0 else ""}" role="tab" aria-selected="{"true" if i==0 else "false"}" data-i="{i}">{j[0]}</button>' for i, j in enumerate(SCEN))
    panels = ""
    for i, (job, tk, trig, before, res) in enumerate(SCEN):
        n = str(len(res)).translate(_FA)
        lis = "".join(f'<li style="--d:{0.9+k*0.55:.2f}s">{_ic2(ic)}<span>{t}</span><b aria-hidden="true">✓</b></li>' for k, (ic, t) in enumerate(res))
        panels += (f'<div class="sc{" on" if i==0 else ""}" role="tabpanel"><p class="sc-before"><em>قبلاً</em> {before}</p>'
                   f'<div class="sc-row"><div class="sc-trig">{_ic2(tk)}<span>{trig}</span></div><i class="sc-ln" aria-hidden="true"></i>'
                   f'<div class="chub">{_ic2("site")}<b>سایت شما</b><span>خودش کار می‌کند</span></div><i class="sc-ln" aria-hidden="true"></i>'
                   f'<ul class="sc-res">{lis}</ul></div>'
                   f'<p class="sc-sum"><b>{n} کار</b> خودش انجام شد و شما دست نزدید؛ فقط کار اصلی‌تان را کردید.</p></div>')
    return ('<section id="connect" class="connsec"><div class="wrap"><span class="kicker kd">همه‌چیز به هم وصل می‌شود</span><h2>سایت شما، وسط همه‌ی کارهایتان</h2>'
      '<p class="intro">هر شغلی که دارید، کارهای تکراری‌اش را می‌شود به سایت سپرد. شغل خودتان را بزنید و ببینید چه اتفاقی می‌افتد.</p>'
      f'<div class="sc-tabs" role="tablist" aria-label="شغل شما">{tabs}</div><div class="sc-bar" aria-hidden="true"><i></i></div>'
      f'<div class="sc-stage">{panels}</div>'
      '<p class="sc-any">و هر کار تکراری دیگری که دارید. <b>بگویید کارتان چیست؛ وصلش می‌کنیم.</b></p>'
      '<div class="cta"><a class="btn btn-big" href="#contact">می‌خواهم برای کار من هم باشد</a></div></div></section>\n')
CONNECT_SEC = connect_sec()

import os as _os
COS = [("digikala","دیجی‌کالا"),("ofood","اُفود (گلرنگ)"),("fanap","فناپ"),("respina","رسپینا"),("shabdiz","شبدیز"),("damdaran","دامداران"),("raizco","هلدینگ رایزکو"),("asiatech","آسیاتک")]
def _co(k,n):
    for e in ("svg","webp","png","jpg"):
        if _os.path.exists(_os.path.join(OUT,"assets","logos",k+"."+e)):
            return f'<li class="lg"><img src="assets/logos/{k}.{e}" alt="{n}" height="58" loading="lazy" decoding="async"></li>'
    return f"<li>{n}</li>"
TRUST_SEC = ('<section id="trust" class="trustsec"><div class="wrap"><span class="kicker">پشتوانه‌ی کار</span><h2>تجربه‌ی همکاری با شرکت‌های بزرگ کشور</h2>'
 '<p class="intro">بیش از <b>۸ سال</b> کار حرفه‌ای در شرکت‌هایی که میلیون‌ها کاربر دارند و خطا در آن‌ها جا ندارد. همان دقت و استانداردها را برای کسب‌وکار شما به کار می‌گیرم.</p>'
 '<div class="cobar" role="list" aria-label="شرکت‌ها"><div class="cotrack"><ul class="cos">' + "".join(_co(k,n) for k,n in COS) + '</ul><ul class="cos" aria-hidden="true">' + "".join(_co(k,n) for k,n in COS) + '</ul></div></div>'
 '<p class="note-s">این‌ها سوابق کاری من است. با هر کدام در قالب کارمند همکاری داشته‌ام.</p>'
 '<div class="cta"><a class="btn btn-ghost" href="about/">رزومه و سابقه‌ی کامل</a></div></div></section>\n')

FLOW_SEC = ('<section id="flow" class="flowsec"><div class="wrap"><span class="kicker kd">ببینید چطور کار می‌کند</span><h2>همه‌چیز به هم وصل می‌شود و خودش کار می‌کند</h2>'
  '<p class="intro">یک پست در اینستاگرام می‌گذارید. خودش روی سایت می‌آید، سفارش مشتری به تلگرام و واتس‌اپ شما می‌رسد و در اکسل ثبت می‌شود. شما فقط کار اصلی‌تان را می‌کنید.</p>'
  + flow_svg_desktop() + flow_svg_mobile() +
  '<ol class="fsteps"><li><b>۱</b><span>پست جدید می‌گذارید</span></li><li><b>۲</b><span>سایت خودکار به‌روز می‌شود</span></li><li><b>۳</b><span>سفارش به پیام‌رسان شما می‌رسد</span></li><li><b>۴</b><span>گزارش خودکار ثبت می‌شود</span></li></ol>'
  '<p class="note-s">نمونه‌ی ایده؛ برای هر کسب‌وکار، دقیقاً متناسب با کار خودش طراحی می‌شود.</p></div></section>\n')

# ---------------- layout ----------------
def head(title, desc, path, r, extra_ld=""):
    url = f"{DOMAIN}/{path}"
    ROBOTS = "index,follow,max-snippet:-1,max-image-preview:large" if LIVE else "noindex,nofollow"
    return f'''<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{ROBOTS}">
<meta name="theme-color" content="#0f766e">
<meta property="og:type" content="website"><meta property="og:locale" content="fa_IR">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta name="twitter:card" content="summary">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' rx='3' fill='%230f766e'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{r}style.css">
<link rel="manifest" href="{r}manifest.webmanifest">
{extra_ld}
</head>
<body>
<a class="skip" href="#top">رفتن به محتوا</a>
<header class="site-head">
<div class="wrap head-row"><a class="brand" id="clock" href="{r}" aria-label="تاریخ و ساعت">{NAME}</a><a class="btn btn-small" href="{r}#contact">درخواست قیمت</a></div>
<nav class="wrap nav" aria-label="منوی اصلی">
<a href="{r}automation/" data-ic="⚙" data-t="اتوماسیون" data-d="کارهای تکراری شما را پیدا و به سامانه می‌سپاریم تا خودش انجام شود." data-p="پاسخ و ارجاع خودکار|گزارش و ثبت داده|ربات و ابزار داخلی">اتوماسیون</a>
<a href="{r}web-design/" data-ic="◧" data-t="طراحی سایت" data-d="سایت فارسی، سریع و روان روی گوشی، متناسب با کار شما، با پنل ساده برای ویرایش." data-p="سایت معرفی|فروشگاه اینترنتی|پنل مدیریت">طراحی سایت</a>
<a href="{r}agents/" data-ic="◎" data-t="ایجنت و MCP" data-d="هر کار حوصله‌سربر را به یک ایجنت هوش مصنوعی بسپارید. ساده توضیح می‌دهم." data-p="ایجنت هوشمند|MCP اتصال امن|Skill دستورالعمل آماده">ایجنت و MCP</a>
<a href="{r}projects/" data-ic="▦" data-t="نمونه‌کارها" data-d="پروژه‌های واقعی با عدد و وضعیت واقعی: فعال یا تحویل‌شده." data-p="سامانه‌های اتوماسیون|ابزارهای شبکه|سایت‌ها">نمونه‌کارها</a>
<a href="{r}about/" data-ic="●" data-t="درباره من" data-d="بیش از ۸ سال تجربه، از نصب شبکه تا ساخت سامانه‌های هوشمند." data-p="مسیر کاری|مهارت‌ها|اصول کار">درباره من</a>
<a href="{r}#contact" data-ic="✉" data-t="تماس" data-d="کارتان را بگویید. اول نتیجه را می‌بینید، بعد درباره‌ی هزینه صحبت می‌کنیم." data-p="واتس‌اپ|ایمیل|گیت‌هاب">تماس</a>
</nav>
<div class="navpanel" id="navpanel" hidden></div>
</header>
<main id="top">
'''

def foot(r):
    links = "".join(f'<a href="{r}{SERV[k]["slug"]}/">{SERV[k]["short"]}</a>' for k in ORDER)
    return f'''</main>
<footer class="site-foot"><div class="wrap">
<nav class="foot-links" aria-label="خدمات">{links}<a href="{r}agents/">ایجنت و MCP</a><a href="{r}projects/">نمونه‌کارها</a><a href="{r}about/">درباره من</a><a href="{r}privacy/">حریم خصوصی</a></nav>
<p class="foot-c">ایمیل: <a href="mailto:milad.sheikh71@gmail.com">milad.sheikh71@gmail.com</a> · واتس‌اپ: <a href="https://wa.me/989370050365">۰۹۳۷۰۰۵۰۳۶۵</a> · <a href="https://github.com/Miiiladiii" target="_blank" rel="noopener">گیت‌هاب</a></p>
<p>© ۱۴۰۵ {NAME}</p></div></footer>
<a class="home-fab" id="homefab" href="{r}index.html#top" aria-label="بازگشت به بالای صفحه اصلی" hidden>⌂ خانه</a>
<script src="{r}script.js" defer></script>
</body></html>
'''

def crumbs(r, items):
    # items: list of (name, path) ; visible + ld
    vis = " › ".join([f'<a href="{r}">خانه</a>'] + [f'<a href="{r}{p}">{n}</a>' if p else f'<span>{n}</span>' for n, p in items])
    return f'<nav class="crumbs wrap" aria-label="مسیر صفحه">{vis}</nav>'

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def breadcrumb_ld(items):
    lst = [{"@type": "ListItem", "position": 1, "name": "خانه", "item": DOMAIN + "/"}]
    for i, (n, p) in enumerate(items, 2):
        lst.append({"@type": "ListItem", "position": i, "name": n, "item": f"{DOMAIN}/{p}" if p else DOMAIN})
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": lst})

CONTACT = '''<section id="contact" style="padding-top:0"><div class="wrap"><div class="contact-box">
<h2>درخواست قیمت رایگان</h2>
<p class="intro">شرح کوتاه کار، بودجه‌ی تقریبی و مهلت را بنویسید تا قیمت اولیه را بفرستم.</p>
<ul class="contact">
<li><a class="btn" href="mailto:milad.sheikh71@gmail.com">ایمیل</a></li>
<li><a class="btn btn-ghost" href="https://wa.me/989370050365">واتس‌اپ</a></li>
<li><a class="btn btn-ghost" href="https://github.com/Miiiladiii" target="_blank" rel="noopener">گیت‌هاب</a></li>
</ul></div></div></section>'''

def faq_html(faq):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)

def faq_ld(faq):
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})

def others(cur, r):
    cards = "".join(f'<a class="mini" href="{r}{SERV[k]["slug"]}/"><b>{SERV[k]["icon"]} {SERV[k]["short"]}</b><span>{SERV[k]["need"]}</span></a>' for k in ORDER if k != cur)
    return f'<section class="band"><div class="wrap"><h2>خدمات دیگر</h2><div class="grid three">{cards}</div></div></section>'

PRICE = lambda t: f'''<section id="pricing"><div class="wrap"><span class="kicker">قیمت</span><h2>قیمت {t}</h2>
<p class="intro">باور من این است که قیمت بعد از دیدن ارزش کار معنا دارد. بررسی اولیه و نمونه‌ی کار رایگان است. وقتی دیدید چه‌قدر به دردتان می‌خورد، درباره‌ی هزینه‌ی منصفانه صحبت می‌کنیم.</p>
<p class="price-val">اول نتیجه را ببینید، بعد هزینه را مشخص می‌کنیم.</p></div></section>'''

PROCESS = '''<section class="band"><div class="wrap"><span class="kicker">روش کار</span><h2>از اولین پیام تا تحویل</h2>
<ol class="steps">
<li><b>گفت‌وگو</b><span>مشکل و هدف را می‌شنوم. اگر ارزشش را نداشته باشد، صادقانه می‌گویم.</span></li>
<li><b>برآورد و طرح</b><span>دامنه‌ی کار، زمان و قیمت مشخص، قبل از شروع.</span></li>
<li><b>ساخت و نمایش</b><span>نسخه‌ی اول زود نشان داده می‌شود و بازخورد شما اعمال می‌شود.</span></li>
<li><b>تحویل و پشتیبانی</b><span>تست، مستندات، آموزش و مدتی پشتیبانی بعد از تحویل.</span></li>
</ol></div></section>'''

def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

def render_proofs(items, r):
    out = ""
    cards = [x for x in items if isinstance(x, str) and not x.startswith("<") and P[x].startswith('<article class="card">')]
    for x in items:
        if x.startswith("<"):
            out += x.replace("{r}", r)
        elif not P[x].startswith('<article class="card">'):
            out += P[x]
    if cards:
        out += '<div class="grid">' + "".join(P[c] for c in cards) + "</div>"
    return out

# ---------------- service pages ----------------
for k in ORDER:
    s = SERV[k]; r = "../"
    bc = [(s["short"], "")]
    li = lambda arr: "".join(f"<li>{x}</li>" for x in arr)
    svc_ld = ld({"@context": "https://schema.org", "@type": "Service", "name": s["h1"], "serviceType": s["short"], "inLanguage": "fa", "areaServed": "IR",
                 "provider": {"@type": "Person", "name": NAME, "url": DOMAIN + "/"}, "description": s["desc"]})
    page = head(s["title"], s["desc"], s["slug"] + "/", r, svc_ld + breadcrumb_ld([(s["short"], s["slug"] + "/")]) + faq_ld(s["faq"]))
    page += crumbs(r, bc)
    page += f'''<section class="page-hero"><div class="wrap"><span class="kicker">{s["short"]}</span><h1>{s["h1"]}</h1><p class="lead">{s["lead"]}</p>
<div class="cta"><a class="btn" href="#contact">درخواست قیمت رایگان</a><a class="btn btn-ghost" href="#examples">دیدن نمونه‌ها</a></div></div></section>
{("<section><div class='wrap'><span class='kicker'>به تفکیک نیاز</span><h2>سایت شما چه چیزی باید داشته باشد؟</h2>" + seg_html() + "</div></section>") if k=='web' else ""}
{("<section><div class='wrap'><span class='kicker'>کجاها؟</span><h2>هر کار تکراری، حتی آن‌هایی که فکرش را هم نمی‌کنید، خودکار می‌شود</h2><p class='intro'>فرقی نمی‌کند در IT باشد یا اداری یا فروش. کاری که روزی ۱۰ دقیقه وقت می‌گیرد، در سال بیش از ۴۰ ساعت است. اگر کاری قاعده‌مند است و تکرار می‌شود، راهی برای سپردنش به سامانه هست.</p>" + auto_map_html(r) + "</div></section>") if k=='automation' else ""}
<section><div class="wrap two"><div><h2>برای چه کسانی؟</h2><ul class="check">{li(s["who"])}</ul></div>
<div><h2>چه کارهایی انجام می‌دهم</h2><ul class="check">{li(s["does"])}</ul></div></div></section>
<section id="examples" class="band"><div class="wrap"><span class="kicker">نمونه‌کار</span><h2>{s["proof_title"]}</h2>
<p class="intro">اعداد مال همان پروژه است. نام سرور، IP و اطلاعات محرمانه حذف شده.</p>
{render_proofs(s["proofs"], r)}</div></section>
{FLOW_SEC if k=='automation' else ''}{SPECIAL_SEC if k in ('web','automation') else ''}
{PRICE(s["short"])}
{PROCESS}
<section><div class="wrap"><span class="kicker">سوال‌های رایج</span><h2>سوال‌های رایج درباره‌ی {s["short"]}</h2>{faq_html(s["faq"])}</div></section>
{others(k, r)}
{CONTACT}
'''
    page += foot(r)
    write(s["slug"] + "/index.html", page)


# ---------------- agents page ----------------
r = "../"
AG_FAQ = [("ایجنت هوش مصنوعی چیست؟","ایجنت یک دستیار هوشمند است که به‌جای فقط جواب دادن، کار چندمرحله‌ای را خودش انجام می‌دهد: اطلاعات را می‌خواند، تصمیم می‌گیرد، ابزارها را به کار می‌برد و نتیجه را گزارش می‌دهد. مثل کارمندی که دستور را یک‌بار می‌گیرد و تا آخر پیش می‌برد."),
 ("MCP چیست؟","MCP (پروتکل زمینه‌ی مدل) یک استاندارد برای وصل کردن هوش مصنوعی به ابزارها و داده‌های شماست، مثل پلی امن بین هوش مصنوعی و حسابداری، فایل‌ها، پایگاه داده، ایمیل یا هر سیستم دیگر. هر دسترسی را من تعریف و محدود می‌کنم."),
 ("Skill (اسکیل) چیست؟","اسکیل یک دستورالعمل آماده برای یک کار مشخص است. هوش مصنوعی هر بار همان کار را دقیقاً به روش و قالب شما انجام می‌دهد، مثل گزارش هفتگی با قالب خودتان یا پاسخ به مشتری با لحن شرکتتان."),
 ("چطور بفهمم کدام را لازم دارم؟","لازم نیست بدانید. کارتان را شرح بدهید. اگر کار مراحل ثابت دارد اسکیل، اگر به سیستم یا داده‌ای نیاز دارد MCP، و اگر چندمرحله‌ای و مستقل است ایجنت پیشنهاد می‌دهم. معمولاً ترکیبشان بهترین است."),
 ("اطلاعات ما امن می‌ماند؟","بله. اول فقط‌خواندنی شروع می‌کنم، هر دسترسی حداقلی و ثبت‌شده است، کارهای مهم تأیید انسانی می‌خواهند و سقف هزینه و کلید خاموش‌کردن دارند. رمز و کلید در کد و لاگ نمی‌ماند."),
 ("ایجنت جای کارمند ما را می‌گیرد؟","هدف، حذف کار حوصله‌سربر است نه آدم. ایجنت کارهای تکراری را انجام می‌دهد و تصمیم‌های مهم با شما می‌ماند."),
 ("برای هر کاری می‌شود ساخت؟","برای هر کار قاعده‌مند و تکراری، بله. اگر مراحلش مشخص باشد یا بشود مشخصش کرد، می‌شود به ایجنت سپرد.")]
AG_CARDS = [("◎","ایجنت","دستیار هوشمندی که کار چندمرحله‌ای را خودش تا آخر انجام می‌دهد.","مثال: پیام مشتریان را می‌خواند، سفارش را ثبت می‌کند و به مسئول خبر می‌دهد."),
 ("⇄","MCP","پل امن بین هوش مصنوعی و سیستم‌های شما: فایل، پایگاه داده، حسابداری، ایمیل.","مثال: هوش مصنوعی مستقیم موجودی انبارتان را می‌بیند و گزارش می‌سازد."),
 ("✦","Skill (اسکیل)","دستورالعمل آماده برای یک کار مشخص تا هر بار دقیقاً به روش شما انجام شود.","مثال: گزارش هفتگی همیشه با همان قالب، همان بخش‌ها و همان لحن.")]
AG_USE = [("حسابداری و مالی","ثبت فاکتور، تطبیق صورت‌حساب، یادآوری پرداخت"),("فروشگاه","پاسخ به سفارش و موجودی، ثبت سفارش، گزارش فروش"),("مدیر IT","دسته‌بندی تیکت، ریست رمز، گزارش دوره‌ای"),("وکیل و مشاور","خلاصه‌ی پرونده، پیش‌نویس نامه، یادآوری جلسه"),("بازاریاب","تولید محتوا، گزارش کمپین، پاسخ به پیام‌ها"),("مدیر و تیم","خلاصه‌ی جلسه، پیگیری کارها، گزارش صبحگاهی")]
cards = "".join(f'<article class="card"><div class="ico">{i}</div><h3>{t}</h3><p>{d}</p><p class="result">{e}</p></article>' for i, t, d, e in AG_CARDS)
use = '<div class="amap">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in AG_USE) + '</div>'
pick = """<div class="grid three"><article class="card"><h3>کارتان مراحل ثابت دارد؟</h3><p>اسکیل می‌سازیم تا هر بار یکسان و درست انجام شود.</p></article>
<article class="card"><h3>به سیستم یا داده‌ای نیاز دارد؟</h3><p>با MCP هوش مصنوعی را امن به آن وصل می‌کنیم.</p></article>
<article class="card"><h3>چندمرحله‌ای و مستقل است؟</h3><p>ایجنتی می‌سازیم که تا آخر پیش ببرد و گزارش بدهد.</p></article></div>"""
ag = head("ساخت ایجنت هوش مصنوعی، MCP و Skill (اسکیل) برای هر کار تکراری | میلاد شیخ",
          "کار تکراری و حوصله‌سربر را به ایجنت هوش مصنوعی، MCP یا Skill بسپارید. ساخت ایجنت اختصاصی برای هر کسب‌وکار و هر نوع کار، با امنیت و تست.",
          "agents/", r, ld({"@context": "https://schema.org", "@type": "Service", "name": "ساخت ایجنت هوش مصنوعی، MCP و Skill", "serviceType": "AI agents", "inLanguage": "fa", "areaServed": "IR", "provider": {"@type": "Person", "name": NAME, "url": DOMAIN + "/"}}) + breadcrumb_ld([("ایجنت و MCP", "agents/")]) + faq_ld(AG_FAQ))
ag += crumbs(r, [("ایجنت و MCP", "")])
ag += f"""<section class="page-hero"><div class="wrap"><span class="kicker">ایجنت · MCP · Skill</span><h1>هر کار تکراری و حوصله‌سربر را به یک ایجنت بسپارید</h1>
<p class="lead">برای هر نوع کار و هر کسب‌وکار، ایجنت، MCP یا Skill اختصاصی می‌سازم. کافی است بگویید چه کاری شما را خسته می‌کند.</p>
<div class="cta"><a class="btn" href="#contact">کارم را بگویم</a><a class="btn btn-ghost" href="#what">این‌ها چیست؟</a></div></div></section>
<section id="what"><div class="wrap"><span class="kicker">ساده توضیح می‌دهم</span><h2>سه ابزار، یک هدف: حذف کار تکراری</h2>
<div class="grid g3">{cards}</div></div></section>
<section class="band"><div class="wrap"><span class="kicker">کدام را لازم دارم؟</span><h2>انتخاب با من است</h2><p class="intro">شما فقط کارتان را شرح بدهید.</p>{pick}</div></section>
<section><div class="wrap"><span class="kicker">برای هر کاری</span><h2>در هر حرفه‌ای جایی برای ایجنت هست</h2><p class="intro">این‌ها نمونه‌ی کارهایی است که می‌شود به ایجنت سپرد. کار شما هر چه باشد، اگر تکراری است راهی دارد.</p>{use}</div></section>
<section class="band"><div class="wrap"><span class="kicker">تجربه‌ی من</span><h2>با هوش مصنوعی روی سیستم واقعی کار کرده‌ام</h2>
<div class="grid three"><article class="card"><h3>دسته‌بندی ۱۶٬۰۳۲ تیکت</h3><p>با مدل‌های زبانی، دقت ۸۹٫۹٪ و کل هزینه‌ی ۴٫۲ دلار، با مقایسه‌ی ۱۳ مدل.</p></article>
<article class="card"><h3>ربات رمز عبور</h3><p>ربات تیکت‌ها را می‌خواند و درخواست‌های ساده را خودش جواب می‌دهد، با تست و قفل ایمنی.</p></article>
<article class="card"><h3>قفل‌های ایمنی برای ایجنت‌ها</h3><p>مجموعه‌ی قوانین و قفل‌های نصب‌شدنی برای کار امن ایجنت‌ها روی زیرساخت واقعی.</p></article></div>
<p style="margin-top:16px"><a class="btn btn-ghost" href="../projects/">نمونه‌کارها</a></p></div></section>
<section><div class="wrap"><span class="kicker">امنیت</span><h2>هر ایجنت با قفل‌هایش تحویل می‌شود</h2>
<div class="principles"><div><b>اول فقط‌خواندنی</b><span>قبل از هر تغییر، فقط می‌بیند و گزارش می‌دهد.</span></div><div><b>تأیید انسانی</b><span>کار مهم و برگشت‌ناپذیر بدون تأیید شما انجام نمی‌شود.</span></div><div><b>سقف و کلید خاموش</b><span>سقف هزینه و تعداد، و خاموش‌کردن با یک دستور.</span></div></div></div></section>
{PRICE("ایجنت و MCP")}
<section class="band"><div class="wrap"><span class="kicker">سوال‌های رایج</span><h2>سوال‌های رایج درباره‌ی ایجنت، MCP و Skill</h2>{faq_html(AG_FAQ)}</div></section>
{CONTACT}"""
ag += foot(r)
write("agents/index.html", ag)

# ---------------- projects page ----------------
r = "../"
pj = head("نمونه‌کارها: اتوماسیون، شبکه، ابزار داخلی و سایت | میلاد شیخ",
          "همه‌ی نمونه‌کارهای میلاد شیخ به تفکیک: اتوماسیون سرویس‌دسک، ابزار داخلی، شبکه و مانیتورینگ، سایت و فروشگاه، با اعداد و وضعیت واقعی.",
          "projects/", r, breadcrumb_ld([("نمونه‌کارها", "projects/")]))
pj += crumbs(r, [("نمونه‌کارها", "")])
pj += '''<section class="page-hero"><div class="wrap"><span class="kicker">نمونه‌کارها</span><h1>پروژه‌هایی که ساخته‌ام، به تفکیک نوع کار</h1>
<ul class="stats stats-lt"><li><strong>+۱۵۰</strong><span>اکسس‌پوینت خودکار برگشته</span></li><li><strong>۱۶٬۰۳۲</strong><span>تیکت تحلیل‌شده با AI</span></li><li><strong>۶٬۰۲۱</strong><span>عملیات پنل پورت سوییچ</span></li><li><strong>۳ سایت</strong><span>هنرمند، فروشگاه، وکیل</span></li></ul>
<p class="lead">هر پروژه وضعیت واقعی‌اش را دارد: <span class="badge badge-live">فعال</span> <span class="badge badge-done">تحویل‌شده</span></p></div></section>'''
for k, ids in [("automation", ["pw", "disc", "play"]), ("tools", ["port", "cfg", "prn"]), ("network", ["ap", "aud", "inv"])]:
    s = SERV[k]
    pj += f'<section class="{"band" if k=="tools" else ""}"><div class="wrap"><h2><a href="{r}{s["slug"]}/">{s["short"]}</a></h2>{render_proofs(ids, r)}<p><a class="btn btn-ghost" href="{r}{s["slug"]}/">درباره‌ی این خدمت</a></p></div></section>'
pj += f'<section><div class="wrap"><h2><a href="{r}{SERV["web"]["slug"]}/">{SERV["web"]["short"]}</a></h2>{SITES.replace("{r}", r)}<p style="margin-top:16px"><a class="btn btn-ghost" href="{r}{SERV["web"]["slug"]}/">درباره‌ی این خدمت</a></p></div></section>'
pj += CONTACT + foot(r)
write("projects/index.html", pj)

# ---------------- about page ----------------
TL = [("۱۴۰۴ تا امروز","پشتیبانی فنی، تیم دیجیتال، دیجی‌کالا","طراحی و ساخت اتوماسیون برای سرویس‌دسک و شبکه."),
("۱۴۰۳ تا ۱۴۰۴","زیرساخت IT، اوفود (گروه گلرنگ)","تأمین سیستم و سخت‌افزار، مدیریت دسترسی کارکنان، راه‌اندازی سرویس چت داخلی و بیشتر کارهای زیرساخت."),
("۱۴۰۱ تا ۱۴۰۳","پشتیبانی فنی، دیجی‌کالا","پشتیبانی فنی سازمانی و کار روی شبکه و سیستم‌های کاربران."),
("۱۴۰۰ تا ۱۴۰۱","کارشناس ارشد شبکه، دماوران","Windows Server و AD DS، سوییچ Cisco و روتر MikroTik، لینک بی‌سیم، CCTV، UPS و تلفن IP."),
("۱۴۰۰","شبکه و هلپ‌دسک، ریزکو هولدینگ",""),
("۱۳۹۸ تا ۱۳۹۹","مهندس NOC، شبدیز","پیکربندی سوییچ Cisco، مانیتورینگ، عیب‌یابی شبکه و پشتیبانی لینک بی‌سیم MikroTik."),
("۱۳۹۷","مهندس شبکه‌ی فعال، فناپ","نصب و پشتیبانی لینک‌های مایکروویو و بی‌سیم نقطه‌به‌نقطه."),
("۱۳۹۶ تا ۱۳۹۷","مهندس شبکه و وایرلس، رسپینا","نصب دکل و آنتن، لینک اختصاصی و اشتراکی، پیکربندی MikroTik و UBNT و مانیتورینگ."),
("۱۳۹۵","پشتیبانی ADSL، آسیاتک","پشتیبانی مشترکین در کال‌سنتر.")]
tl = "".join(f'<li><span class="when">{a}</span><h3>{b}</h3>{"<p>"+c+"</p>" if c else ""}</li>' for a, b, c in TL)
ab = head("درباره میلاد شیخ: بیش از ۸ سال تجربه در شبکه، IT و اتوماسیون",
          "میلاد شیخ، مهندس اتوماسیون و شبکه. سابقه در دیجی‌کالا، اوفود، شبدیز، رسپینا و ...، مدارک CCNA، Network+، MTCNA و MTCWE.",
          "about/", r, ld({"@context": "https://schema.org", "@type": "Person", "name": NAME, "url": DOMAIN + "/about/", "jobTitle": "مهندس اتوماسیون و شبکه", "inLanguage": "fa",
                          "alumniOf": "دانشگاه غزالی", "knowsAbout": ["اتوماسیون", "شبکه", "Cisco", "MikroTik", "Python", "Active Directory"]}) + breadcrumb_ld([("درباره من", "about/")]))
ab += crumbs(r, [("درباره من", "")])
ab += f'''<section class="page-hero"><div class="wrap"><span class="kicker">درباره من</span><h1>{NAME}، مهندس اتوماسیون و شبکه</h1>
<p class="lead">بیش از ۸ سال کار واقعی در شبکه، وایرلس، NOC و پشتیبانی IT. از نصب دکل و لینک بی‌سیم شروع کردم و امروز برای یک سازمان بزرگ اتوماسیون طراحی و می‌سازم. هر پروژه را خودم تنها طراحی، می‌سازم و تا محیط واقعی می‌برم.</p></div></section>
<section class="band"><div class="wrap"><h2>اصولی که در هر پروژه رعایت می‌کنم</h2><div class="principles">
<div><b>اول فقط‌خواندنی</b><span>قبل از هر تغییر، روی داده‌ی واقعی بدون دست زدن به آن آزمایش می‌کنم.</span></div>
<div><b>حالت سایه</b><span>سامانه مدتی فقط پیشنهاد می‌دهد و انسان تصمیم می‌گیرد.</span></div>
<div><b>قفل و برگشت</b><span>کلید خاموش‌کردن، سقف تعداد، ثبت همه‌ی کارها و بازگشت با یک دستور.</span></div>
<div><b>اگر مطمئن نیست، انسان</b><span>سامانه حدس نمی‌زند. موردهای مبهم به یک فرد می‌رسد.</span></div>
<div><b>تست خودکار</b><span>پروژه‌ها با صدها تست تحویل می‌شوند.</span></div>
<div><b>امنیت از طراحی</b><span>رمز و کلید در لاگ و کد نمی‌ماند. دسترسی‌ها حداقلی و قابل ردیابی است.</span></div></div></div></section>
<section><div class="wrap"><h2>مسیر کاری</h2><ol class="timeline">{tl}</ol>
<div class="grid" style="margin-top:30px"><article class="card"><h3>مهارت‌ها</h3><ul>
<li><b>توسعه و اتوماسیون:</b> Python (Flask، Netmiko، Paramiko)، PowerShell، Bash، REST API، Git، تست خودکار</li>
<li><b>شبکه:</b> Cisco IOS، VLAN/STP، PoE، MikroTik، UBNT، NetBox، PRTG</li>
<li><b>زیرساخت:</b> Linux، Docker، Active Directory، Exchange، ServiceDesk Plus</li>
<li><b>داده و AI:</b> SQL و DuckDB، دسته‌بندی با LLM، سنجش دقت، کنترل هزینه</li></ul></article>
<article class="card"><h3>تحصیلات و مدارک</h3><ul><li>کارشناسی مهندسی نرم‌افزار، دانشگاه غزالی، معدل ۱۸٫۷۵ از ۲۰</li><li>CCNA · CompTIA Network+ · MTCNA · MTCWE</li></ul></article></div></div></section>
{CONTACT}{foot(r)}'''
write("about/index.html", ab)

R1 = ["اتوماسیون کار تکراری","طراحی سایت و فروشگاه","پنل و ابزار داخلی","شبکه و مانیتورینگ","تحلیل داده با هوش مصنوعی","گزارش خودکار"]
R2 = ["ربات رمز عبور","ترمیم خودکار اکسس‌پوینت","تحلیل ۱۶٬۰۳۲ تیکت","پنل پورت سوییچ","تولید کانفیگ Cisco","سایت هنرمند","فروشگاه عطر","سایت وکیل"]
# ---------------- home ----------------
r = ""
tiles = ""
for k in ORDER:
    s = SERV[k]
    tiles += f'<a class="tile" href="{s["slug"]}/"><span class="ico">{s["icon"]}</span><b>{s["need"]}</b><span class="t2">{s["short"]}</span><span class="go">ببینید ←</span></a>'
home_ld = ld({"@context": "https://schema.org", "@type": "ProfessionalService", "name": NAME + " | اتوماسیون، شبکه و طراحی سایت", "url": DOMAIN + "/", "inLanguage": "fa", "areaServed": "IR",
              "founder": {"@type": "Person", "name": NAME}, "description": "اتوماسیون فرایندها، ابزار داخلی، خدمات شبکه و طراحی سایت.",
              "hasOfferCatalog": {"@type": "OfferCatalog", "name": "خدمات", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": SERV[k]["short"], "url": f"{DOMAIN}/{SERV[k]['slug']}/"}} for k in ORDER]}})
home_faq = [("با چه کارهایی می‌توانم به شما مراجعه کنم؟", "چهار دسته: طراحی سایت و فروشگاه، اتوماسیون کارهای تکراری IT و پشتیبانی، ساخت پنل و ابزار داخلی، و خدمات شبکه و مانیتورینگ."),
            ("هزینه چطور تعیین می‌شود؟", "اول بررسی اولیه و نمونه‌ی کار را رایگان می‌بینید. بعد از اینکه دیدید چه‌قدر به دردتان می‌خورد، درباره‌ی هزینه‌ی منصفانه صحبت می‌کنیم."),
            ("از کجا بدانم می‌توانید کار را انجام دهید؟", "نمونه‌کارها با اعداد و وضعیت واقعی در صفحه‌ی نمونه‌کارها است."),
            ("اطلاعات ما امن می‌ماند؟", "کار را با دسترسی حداقلی و ابتدا فقط‌خواندنی شروع می‌کنم. رمز و کلید در کد و لاگ نمی‌ماند و هر عملیات ثبت می‌شود.")]
hm = head("میلاد شیخ | اتوماسیون فرایندها، خدمات شبکه، ابزار داخلی و طراحی سایت",
          "میلاد شیخ: بیش از ۸ سال تجربه در شبکه و IT. اتوماسیون کارهای تکراری، پنل و ابزار داخلی، خدمات شبکه و طراحی سایت و فروشگاه. نمونه‌کار واقعی با اعداد.",
          "", r, home_ld)
hm += f'''<section class="hero-full" id="hero"><div class="scene" aria-hidden="true"><div class="grid-bg"></div><i class="orb o1"></i><i class="orb o2"></i>
<div class="flow"><div class="rail"></div><div class="tk" style="--i:0"><span class="a">گزارش هفتگی</span><span class="b">✓ انجام شد</span></div><div class="tk" style="--i:1"><span class="a">ثبت فاکتور</span><span class="b">✓ انجام شد</span></div><div class="tk" style="--i:2"><span class="a">ریست رمز</span><span class="b">✓ انجام شد</span></div><div class="tk" style="--i:3"><span class="a">پاسخ به پیام</span><span class="b">✓ انجام شد</span></div><div class="tk" style="--i:4"><span class="a">یادآوری پرداخت</span><span class="b">✓ انجام شد</span></div><div class="tk" style="--i:5"><span class="a">ثبت سفارش</span><span class="b">✓ انجام شد</span></div><div class="tk" style="--i:6"><span class="a">بکاپ سرور</span><span class="b">✓ انجام شد</span></div><div class="core"><i class="ring"></i><svg viewBox="0 0 120 90"><g class="g1"><circle cx="46" cy="45" r="27" fill="none" stroke="#7dd3fc" stroke-width="11" stroke-dasharray="10.6 10.6"/><circle cx="46" cy="45" r="25" fill="#0c3560" stroke="#38bdf8" stroke-width="3"/><circle cx="46" cy="45" r="8" fill="#7dd3fc"/></g><g class="g2"><circle cx="90" cy="30" r="17" fill="none" stroke="#bae6fd" stroke-width="8" stroke-dasharray="7 6.8"/><circle cx="90" cy="30" r="15" fill="#0c3560" stroke="#7dd3fc" stroke-width="2.5"/><circle cx="90" cy="30" r="5" fill="#bae6fd"/></g></svg></div></div>
<div class="freed"><b>⏱</b> <span id="freed">۰ دقیقه</span> آزاد شد</div></div><canvas id="snow" aria-hidden="true"></canvas><div class="wrap">
<h1>خودکارش کن؛ <em>وقتت را آزاد کن</em></h1>
<p class="lead">بخش بزرگی از کارهایی که هر روز انجام می‌دهید خودکار می‌شود. خودتان به‌سادگی مدیریتش می‌کنید و دانش فنی نمی‌خواهد.</p>
<ul class="chips"><li>خودش کار می‌کند</li><li>مدیریتش ساده است</li><li>بدون دانش فنی</li></ul>
<p class="try">مثلاً <span class="rot" id="rot">گزارش‌گیری</span> را به سامانه بسپارید.</p>
<div class="cta"><a class="btn btn-big" href="#automation">اتوماسیون کار تکراری</a><a class="btn btn-big btn-ghost" href="#web">طراحی سایت</a></div>
</div><a class="scroll-hint" href="#automation" aria-label="پایین‌تر">↓</a></section>
<div class="ribbon" aria-hidden="true"><div class="rtrack">{"".join("<span>"+x+"</span>" for x in R1*2)}</div></div>

{TRUST_SEC}{FLOW_SEC}{CONNECT_SEC}{WHY_SEC}<section id="automation"><div class="wrap"><span class="kicker">اتوماسیون</span><h2>هر کار تکراری، حتی آن‌هایی که فکرش را هم نمی‌کنید، خودکار می‌شود</h2>
<p class="intro">کاری که روزی فقط ۱۰ دقیقه وقت می‌گیرد، در یک سال کاری بیش از <b>۴۰ ساعت</b> از عمر شماست. چند کار از این دست را خودکار کنید و ببینید چه‌قدر وقت آزاد می‌شود.</p>
<div class="benefits"><div><strong>⏱</strong><b>وقت آزاد</b><span>ساعت‌هایی که صرف کار تکراری می‌شد، به کار اصلی شما برمی‌گردد.</span></div><div><strong>✓</strong><b>خطای کمتر</b><span>سامانه هر بار دقیقاً همان مراحل را انجام می‌دهد، بدون خستگی و فراموشی.</span></div><div><strong>∞</strong><b>همیشه آماده</b><span>شب و جمعه و تعطیلات هم کار انجام می‌شود، بدون اینکه شما باشید.</span></div></div>
{auto_map_html("", 4)}
<div class="cta"><a class="btn" href="automation/">اتوماسیون</a><a class="btn btn-ghost" href="projects/">نمونه‌کارها</a></div></div></section>

<section id="web" class="band"><div class="wrap"><span class="kicker">طراحی سایت</span><h2>سایت شما چه چیزی باید داشته باشد؟</h2>
{seg_html(3)}
<div class="cta"><a class="btn" href="web-design/">طراحی سایت</a><a class="btn btn-ghost" href="web-design/#examples">سایت‌های ساخته‌شده</a></div></div></section>

<section id="agents"><div class="wrap"><span class="kicker">ایجنت · MCP · Skill</span><h2>کار حوصله‌سربر دارید؟ به یک ایجنت بسپارید</h2>
<p class="intro">برای هر نوع کار، ایجنت هوش مصنوعی، MCP (اتصال امن به سیستم‌هایتان) یا Skill (دستورالعمل آماده برای یک کار) اختصاصی می‌سازم.</p>
<div class="tiles"><a class="tile" href="agents/"><span class="ico">◎</span><b>ایجنت</b><span class="t2">دستیاری که کار چندمرحله‌ای را تا آخر انجام می‌دهد</span><span class="go">بیشتر ←</span></a>
<a class="tile" href="agents/"><span class="ico">⇄</span><b>MCP</b><span class="t2">پل امن بین هوش مصنوعی و سیستم‌های شما</span><span class="go">بیشتر ←</span></a></div>
<p style="margin-top:14px"><a class="btn" href="agents/">ایجنت، MCP و Skill چیست؟</a></p></div></section>
{ig_home("")}<section id="try-first"><div class="wrap"><span class="kicker">بدون ریسک</span><h2>اول ببینید، بعد درباره‌ی هزینه صحبت می‌کنیم</h2>
<ol class="steps"><li><b>کارتان را بگویید</b><span>یک کار تکراری که شما را خسته می‌کند.</span></li><li><b>نتیجه را ببینید</b><span>بررسی و نمونه‌ی اولیه‌ی کار رایگان است.</span></li><li><b>بعد هزینه</b><span>وقتی دیدید چه‌قدر به دردتان می‌خورد، هزینه‌ی منصفانه را با هم مشخص می‌کنیم.</span></li></ol></div></section>
{SPECIAL_SEC}
{JOBS_SEC}{LATE_SEC}
<div class="ribbon rib2" aria-hidden="true"><div class="rtrack rev">{"".join("<span>"+x+"</span>" for x in R2*2)}</div></div>
{CONTACT}
{foot(r)}'''
if IG_POSTS: hm = hm.replace('script.js" defer></script>', 'script.js" defer></script><script src="ig.js" defer></script>')
write("index.html", hm)



# ---------------- privacy, 404, manifest, sw, headers ----------------
r = "../"
pv = head("حریم خصوصی و شرایط استفاده | میلاد شیخ", "این سایت هیچ اطلاعاتی از بازدیدکنندگان جمع‌آوری یا ذخیره نمی‌کند. توضیح کوتاه درباره‌ی حریم خصوصی و شرایط همکاری.", "privacy/", r)
pv += crumbs(r, [("حریم خصوصی", "")])
pv += """<section class="page-hero"><div class="wrap"><h1>حریم خصوصی و شرایط استفاده</h1><p class="lead">کوتاه و روشن.</p></div></section>
<section><div class="wrap" style="max-width:780px">
<h2>اطلاعات شما</h2><p>این سایت کوکی، ردیاب یا ابزار آمارگیری ندارد و هیچ اطلاعاتی از بازدیدکنندگان ذخیره نمی‌کند. چیزهایی که در بخش پشتیبانی یا فرم درخواست می‌نویسید در مرورگر خودتان می‌ماند و فقط وقتی دکمه‌ی ارسال را بزنید، از طریق واتس‌اپ یا ایمیل خودتان برای من فرستاده می‌شود.</p>
<h2>تماس و همکاری</h2><p>پیام‌هایی که برایم می‌فرستید فقط برای پاسخ به درخواست شما استفاده می‌شود و با کسی به اشتراک گذاشته نمی‌شود.</p>
<h2>اطلاعات پروژه‌ها</h2><p>در نمونه‌کارها اطلاعات محرمانه‌ی سازمان‌ها مثل نام سرور، آدرس و داده‌ی کاربران آورده نشده است. اعداد فقط مربوط به همان پروژه است.</p>
<h2>محتوای سایت</h2><p>متن و طراحی این سایت متعلق به میلاد شیخ است. استفاده از آن بدون اجازه مجاز نیست.</p></div></section>"""
pv += foot(r)
write("privacy/index.html", pv)

nf = head("صفحه پیدا نشد | میلاد شیخ", "صفحه‌ی مورد نظر پیدا نشد.", "404.html", "/").replace('<meta name="robots" content="{ROBOTS}">','<meta name="robots" content="noindex">')
nf += """<section class="page-hero" style="padding:90px 0"><div class="wrap" style="text-align:center"><h1>۴۰۴ | این صفحه پیدا نشد</h1><p class="lead" style="margin-inline:auto">شاید آدرس عوض شده. از اینجا ادامه بدهید:</p>
<div class="cta" style="justify-content:center"><a class="btn" href="/">صفحه اصلی</a><a class="btn btn-ghost" href="/automation/">اتوماسیون</a><a class="btn btn-ghost" href="/web-design/">طراحی سایت</a></div></div></section>""" + foot("/")
write("404.html", nf)
write("manifest.webmanifest", json.dumps({"name": "میلاد شیخ | اتوماسیون و طراحی سایت", "short_name": "میلاد شیخ", "lang": "fa", "dir": "rtl", "start_url": "./index.html", "display": "standalone", "background_color": "#f3f8fd", "theme_color": "#0369a1", "icons": []}, ensure_ascii=False))
files = ["./", "index.html", "style.css", "fonts/Vazirmatn.woff2", "script.js", "assets/img/marjandokht-cover.webp"] + [p + "/index.html" for p in (["instagram"] if IG_POSTS else []) + ["agents", "automation", "web-design", "internal-tools", "network", "projects", "about", "privacy"]]
write("sw.js", "const V='v'+" + json.dumps(str(__import__('time').time())) + ";const F=" + json.dumps(files) + ";\nself.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))});\nself.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});\nself.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(V).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request)))});\n")
write("_headers", "/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n  Content-Security-Policy: default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'; connect-src 'self'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/*.css\n  Cache-Control: public, max-age=3600\n/*.js\n  Cache-Control: public, max-age=3600\n")


# ---------------- instagram page ----------------
if IG_POSTS:
    r = "../"
    cnt = {}
    for p in IG_POSTS:
        for t in p.get("tags", []): cnt[t] = cnt.get(t, 0) + 1
    chips = '<button class="ig-chip on" data-f="">همه <b>' + str(len(IG_POSTS)).translate(_FA) + '</b></button>' + "".join(f'<button class="ig-chip" data-f="{_e(t)}">{_e(t)} <b>{str(n).translate(_FA)}</b></button>' for t, n in sorted(cnt.items(), key=lambda x: -x[1])[:8])
    ip = head("پست‌های اینستاگرام | میلاد شیخ", "آخرین پست‌های اینستاگرام که خودکار روی سایت نمایش داده می‌شود.", "instagram/", r, breadcrumb_ld([("اینستاگرام", "instagram/")]))
    ip += crumbs(r, [("اینستاگرام", "")])
    ip += '<section class="page-hero"><div class="wrap"><span class="kicker">اینستاگرام</span><h1>پست‌های ما، خودکار از اینستاگرام</h1><p class="lead">هر پستی که با هشتگ مخصوص در اینستاگرام بگذاریم، بدون هیچ کاری از ما اینجا می‌آید.</p></div></section>'
    ip += f'<section><div class="wrap"><div class="ig-chips">{chips}</div><div class="ig-grid ig-all">' + "".join(ig_card(p, r) for p in IG_POSTS) + '</div></div></section>' + IG_LB + CONTACT
    ip += foot(r).replace('script.js" defer></script>', 'script.js" defer></script><script src="../ig.js" defer></script>')
    write("instagram/index.html", ip)

# ---------------- sitemap / robots ----------------
urls = [""] + [SERV[k]["slug"] + "/" for k in ORDER] + ["agents/", "projects/", "about/", "privacy/"] + (["instagram/"] if IG_POSTS else [])
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{DOMAIN}/{u}</loc></url>\n" for u in urls) + "</urlset>\n"
write("sitemap.xml", sm)
write("robots.txt", (f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n") if LIVE else "User-agent: *\nDisallow: /\n")
print("ok", urls)

# ---- make links work when opened as local files (no server) ----
import re, glob
def fix(m):
    h = m.group(2)
    if re.match(r'^(https?:|mailto:|data:|#)', h) or h.endswith('.html') or '.' in h.split('/')[-1] and h.split('/')[-1]:
        return m.group(0)
    base, _, frag = h.partition('#')
    if base == '': base = './'
    if base.endswith('/'): base += 'index.html'
    return f'{m.group(1)}"{base}{"#"+frag if frag else ""}"'
for f in glob.glob(OUT + '/**/*.html', recursive=True):
    t = open(f, encoding='utf-8').read()
    t = re.sub(r'(href=)"([^"]*)"', fix, t)
    open(f, 'w', encoding='utf-8').write(t)
