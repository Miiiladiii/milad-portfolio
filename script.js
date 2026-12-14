/* ساعت، برف و افکت‌ها. سبک و بدون کتابخانه */
(function () {
  'use strict';
  var fa = function (n) { return Number(n).toLocaleString('fa-IR'); };
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function clock() {
    var c = document.getElementById('clock'); if (!c) return;
    var d = new Intl.DateTimeFormat('fa-IR-u-ca-persian', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
    var t = new Intl.DateTimeFormat('fa-IR', { hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false });
    function tick() { var n = new Date(); c.innerHTML = '<span class="ck-d">' + d.format(n) + '</span><span class="ck-t">' + t.format(n) + '</span>'; }
    tick(); setInterval(tick, 1000);
  }

  function snow() {
    var cv = document.getElementById('snow'); if (!cv || calm) return;
    var x = cv.getContext('2d'), W, H, F = [], N = window.innerWidth < 700 ? 26 : 52, run = true;
    var G = ['✓', '⚙', '✉', '⏱', '01', '</>', '%', '✓', '10'];
    function size() { W = cv.width = cv.offsetWidth; H = cv.height = cv.offsetHeight; }
    size(); window.addEventListener('resize', size);
    for (var i = 0; i < N; i++) {
      var g = i % 3 === 0 ? null : G[i % G.length];
      F.push({ x: Math.random() * 2000, y: Math.random() * 1200, r: Math.random() * 2 + .8, s: Math.random() * 10 + 13, v: Math.random() * .7 + .35, p: Math.random() * 6, g: g, o: Math.random() * .3 + .25 });
    }
    function step() {
      if (!run) return; x.clearRect(0, 0, W, H); x.textAlign = 'center';
      for (var i = 0; i < F.length; i++) {
        var f = F[i]; f.y += f.v; f.p += .01; f.x += Math.sin(f.p) * .4;
        if (f.y > H + 20) { f.y = -20; f.x = Math.random() * W; } if (f.x > W) f.x = 0; if (f.x < 0) f.x = W;
        if (f.g) { x.font = '700 ' + f.s + 'px Tahoma,sans-serif'; x.fillStyle = f.g === '✓' ? 'rgba(134,239,172,' + f.o + ')' : 'rgba(186,230,253,' + f.o + ')'; x.fillText(f.g, f.x, f.y); }
        else { x.fillStyle = 'rgba(255,255,255,.8)'; x.beginPath(); x.arc(f.x, f.y, f.r, 0, 6.3); x.fill(); }
      }
      requestAnimationFrame(step);
    }
    document.addEventListener('visibilitychange', function () { run = !document.hidden; if (run) step(); });
    step();
  }

  /* کلمه‌ی چرخان در تیتر */
  function rotate() {
    var r = document.getElementById('rot'); if (!r || calm) return;
    var w = ['گزارش‌گیری', 'پاسخ به پیام‌ها', 'ثبت فاکتور', 'یادآوری پرداخت', 'ارسال ایمیل', 'بررسی سیستم‌ها', 'ثبت سفارش'], i = 0;
    setInterval(function () { r.classList.add('out'); setTimeout(function () { i = (i + 1) % w.length; r.textContent = w[i]; r.classList.remove('out'); }, 350); }, 2400);
  }

  /* ظاهر شدن با اسکرول + شمارنده */
  function reveal() {
    var els = document.querySelectorAll('.card,.tile,.amap>div,.proj,.case,.steps li,.principles>div,.timeline li,.check li,.stats-lt li,details,.contact-box,h2,.kicker');
    if (!('IntersectionObserver' in window) || calm) return;
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); count(e.target); } });
    }, { threshold: .12, rootMargin: '0px 0px -30px 0px' });
    els.forEach(function (el, i) { el.classList.add('rv'); el.style.transitionDelay = (i % 4) * 70 + 'ms'; io.observe(el); });
  }
  function count(el) {
    var s = el.querySelector && el.querySelector('strong'); if (!s || s.dataset.done) return; s.dataset.done = 1;
    var txt = s.textContent, m = txt.match(/[۰-۹٬]+/); if (!m) return;
    var tgt = parseInt(m[0].replace(/٬/g, '').replace(/[۰-۹]/g, function (d) { return '۰۱۲۳۴۵۶۷۸۹'.indexOf(d); }), 10); if (!tgt) return;
    var t0 = null; function f(ts) { if (!t0) t0 = ts; var p = Math.min(1, (ts - t0) / 1200), e = 1 - Math.pow(1 - p, 3); s.textContent = txt.replace(m[0], fa(Math.round(tgt * e))); if (p < 1) requestAnimationFrame(f); }
    requestAnimationFrame(f);
  }

  /* حرکت ملایم کارت‌ها با ماوس */
  function tilt() {
    if (calm || !window.matchMedia('(hover: hover)').matches) return;
    document.querySelectorAll('.tile,.case').forEach(function (c) {
      c.addEventListener('mousemove', function (e) { var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5; c.style.transform = 'perspective(700px) rotateY(' + (x * 6) + 'deg) rotateX(' + (-y * 6) + 'deg) translateY(-3px)'; });
      c.addEventListener('mouseleave', function () { c.style.transform = ''; });
    });
  }

  /* پارالاکس بنر */
  function parallax() {
    var h = document.querySelector('.hero-full .wrap'); if (!h || calm) return; var t = false;
    window.addEventListener('scroll', function () { if (t) return; t = true; requestAnimationFrame(function () { var y = Math.min(window.scrollY, 600); h.style.transform = 'translateY(' + (y * .18) + 'px)'; h.style.opacity = 1 - y / 700; t = false; }); }, { passive: true });
  }


  /* پشتیبانی فوری و ساخت خودکار درخواست */
  var KB = [
    { q: 'قیمت و هزینه‌ی کار چقدر است؟', k: 'قیمت هزینه چقدر تومان نرخ تعرفه پول', a: 'اول بررسی اولیه و نمونه‌ی کار را رایگان می‌بینید. بعد از اینکه دیدید چه‌قدر به دردتان می‌خورد، درباره‌ی هزینه‌ی منصفانه صحبت می‌کنیم.' },
    { q: 'ساخت سایت چقدر طول می‌کشد؟', k: 'زمان مدت طول چقدر سایت ساخت تحویل', a: 'سایت معرفی معمولاً چند روز تا دو هفته است. فروشگاه بسته به امکانات بیشتر طول می‌کشد. زمان دقیق قبل از شروع گفته می‌شود.' },
    { q: 'چه کارهایی را می‌شود خودکار کرد؟', k: 'اتوماسیون خودکار تکراری کار چه کارهایی', a: 'هر کار قاعده‌مند و تکراری: پاسخ به درخواست‌ها، گزارش‌گیری، ثبت داده، ارسال اعلان، بررسی دوره‌ای سیستم‌ها و ارجاع کار. اگر مراحلش مشخص است، می‌شود خودکارش کرد.' },
    { q: 'طراحی فروشگاه اینترنتی هم انجام می‌دهید؟', k: 'فروشگاه فروش آنلاین سبد خرید محصول', a: 'بله. فروشگاه با دسته‌بندی، جست‌وجو، سبد خرید، انتخاب مشخصات و پنل مدیریت محصول. نمونه‌اش در بخش طراحی سایت هست.' },
    { q: 'اطلاعات ما امن می‌ماند؟', k: 'امن امنیت اطلاعات داده رمز محرمانه', a: 'بله. کار با دسترسی حداقلی و ابتدا فقط‌خواندنی شروع می‌شود، رمز و کلید در کد و لاگ نمی‌ماند و هر عملیات ثبت می‌شود.' },
    { q: 'بعد از تحویل پشتیبانی می‌کنید؟', k: 'پشتیبانی بعد تحویل نگهداری مشکل', a: 'بله. هر پروژه مستندات دارد و مدتی پشتیبانی بعد از تحویل شامل آن است.' },
    { q: 'برای شبکه و مانیتورینگ چه می‌کنید؟', k: 'شبکه سوییچ وایرلس مانیتورینگ سیسکو میکروتیک اینترنت', a: 'کانفیگ و عیب‌یابی Cisco و MikroTik، وایرلس، مانیتورینگ با PRTG و سیستم‌های خودترمیم‌شونده مثل برگرداندن خودکار اکسس‌پوینت.' },
    { q: 'چطور شروع کنیم؟', k: 'شروع چطور تماس سفارش درخواست', a: 'یک شرح کوتاه از کار تکراری‌تان بنویسید. از فرم سمت چپ استفاده کنید تا پیام آماده به واتس‌اپ برود.' },
    { q: 'پروژه‌های قبلی شما چه بوده؟', k: 'نمونه کار پروژه سابقه قبلی', a: 'ربات بازیابی رمز عبور، ترمیم خودکار اکسس‌پوینت، تحلیل ۱۶٬۰۳۲ تیکت با AI، پنل پورت سوییچ و چند سایت. همه در صفحه‌ی نمونه‌کارها است.' }
  ];
  function norm(t) { return (t || '').toLowerCase().replace(/[ي]/g, 'ی').replace(/[ك]/g, 'ک').replace(/[‌\u200c]/g, ' ').replace(/[؟?!.،,]/g, ' '); }
  function waLink(text) { var a = document.querySelector('.contact a[href^="https://wa.me"]'); return a ? a.getAttribute('href') + '?text=' + encodeURIComponent(text) : '#contact'; }
  function support() {
    var q = document.getElementById('sq'); if (!q) return; var out = document.getElementById('sq-out'), chips = document.getElementById('sq-chips');
    function show(list, raw) {
      if (!list.length) { out.innerHTML = '<div class="sq-a"><p>جوابی در پایگاه دانش پیدا نشد. سوالتان را برای میلاد بفرستید:</p><a class="btn btn-small" target="_blank" rel="noopener" href="' + waLink('سلام، سوالم این است: ' + raw) + '">ارسال سوال در واتس‌اپ</a></div>'; return; }
      out.innerHTML = list.map(function (x) { return '<div class="sq-a"><b>' + x.q + '</b><p>' + x.a + '</p></div>'; }).join('');
    }
    function run() {
      var raw = q.value.trim(); if (!raw) { out.innerHTML = ''; return; }
      var w = norm(raw).split(/\s+/).filter(function (x) { return x.length > 1; });
      var sc = KB.map(function (x) { var h = norm(x.q + ' ' + x.k), s = 0; w.forEach(function (t) { if (h.indexOf(t) > -1) s += 2; else if (t.length > 3 && h.indexOf(t.slice(0, t.length - 1)) > -1) s += 1; }); return { x: x, s: s }; })
        .filter(function (r) { return r.s > 0; }).sort(function (a, b) { return b.s - a.s; }).slice(0, 2).map(function (r) { return r.x; });
      show(sc, raw);
    }
    q.addEventListener('input', run);
    [0, 2, 1, 4].forEach(function (i) { var b = document.createElement('button'); b.type = 'button'; b.textContent = KB[i].q; b.onclick = function () { q.value = KB[i].q; run(); }; chips.appendChild(b); });
    var n = document.getElementById('rq-n'), t = document.getElementById('rq-t'), go = document.getElementById('rq-go');
    function upd() { var txt = 'سلام، درخواست قیمت دارم.\nنوع کار: ' + n.value + '\nشرح: ' + (t.value.trim() || '(در گفت‌وگو توضیح می‌دهم)'); go.href = waLink(txt); go.target = '_blank'; go.rel = 'noopener'; }
    n.addEventListener('change', upd); t.addEventListener('input', upd); upd();
  }
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('/sw.js');
  /* شمارنده‌ی وقت آزادشده */
  function freed() {
    var e = document.getElementById('freed'); if (!e) return; var m = 0;
    function show() { var h = Math.floor(m / 60), r = m % 60; e.textContent = (h ? fa(h) + ' ساعت و ' : '') + fa(r) + ' دقیقه'; }
    show(); if (calm) { m = 150; show(); return; }
    setInterval(function () { m += 12; if (m > 480) m = 12; show(); }, 2200);
  }
  /* منوی شیشه‌ای: اول توضیح، بعد ورود */
  function navpanel() {
    var nav = document.querySelector('.nav'), p = document.getElementById('navpanel'); if (!nav || !p) return;
    var links = nav.querySelectorAll('a'), cur = null;
    function close() { p.hidden = true; cur = null; links.forEach(function (l) { l.classList.remove('on'); }); }
    function open(a) {
      cur = a; links.forEach(function (l) { l.classList.toggle('on', l === a); });
      var pts = (a.dataset.p || '').split('|').map(function (t) { return '<li>' + t + '</li>'; }).join('');
      p.innerHTML = '<div class="np-in"><span class="np-ic">' + a.dataset.ic + '</span><div class="np-tx"><b>' + a.dataset.t + '</b><p>' + a.dataset.d + '</p><ul>' + pts + '</ul></div>' +
        '<div class="np-act"><a class="btn" href="' + a.getAttribute('href') + '">رفتن به ' + a.dataset.t + ' ←</a><button type="button" class="np-x" aria-label="بستن">✕</button></div></div>';
      p.hidden = false; p.querySelector('.np-x').onclick = close;
      p.querySelector('.btn').addEventListener('click', close);
    }
    links.forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); if (cur === a) close(); else open(a); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    document.addEventListener('click', function (e) { if (cur && !e.target.closest('.site-head')) close(); });
  }
  function fab() {
    var b = document.getElementById('homefab'); if (!b) return;
    var home = !!document.getElementById('hero');
    if (home) b.setAttribute('href', '#top');
    function u() { b.hidden = window.scrollY < 500; }
    window.addEventListener('scroll', u, { passive: true }); u();
    if (home) b.addEventListener('click', function (e) { e.preventDefault(); window.scrollTo({ top: 0, behavior: calm ? 'auto' : 'smooth' }); });
  }
  function scen() {
    var root = document.getElementById('connect'); if (!root) return;
    var tabs = [].slice.call(root.querySelectorAll('.sc-tab')), ps = [].slice.call(root.querySelectorAll('.sc')), bar = root.querySelector('.sc-bar');
    var i = 0, t = null, hold = false, vis = false, MS = 7000;
    function show(n) {
      i = (n + ps.length) % ps.length;
      tabs.forEach(function (b, k) { b.classList.toggle('on', k === i); b.setAttribute('aria-selected', k === i ? 'true' : 'false'); });
      ps.forEach(function (p, k) { p.classList.remove('on'); if (k === i) { void p.offsetWidth; p.classList.add('on'); } });
      bar.classList.remove('run'); void bar.offsetWidth; if (!calm && !hold && vis) bar.classList.add('run');
      clearTimeout(t); if (!calm && !hold && vis) t = setTimeout(function () { show(i + 1); }, MS);
    }
    tabs.forEach(function (b, k) { b.addEventListener('click', function () { hold = true; show(k); }); });
    root.addEventListener('mouseenter', function () { hold = true; clearTimeout(t); bar.classList.remove('run'); });
    root.addEventListener('mouseleave', function () { hold = false; show(i); });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (e) { vis = e[0].isIntersecting; show(i); }, { threshold: 0.3 }).observe(root);
    } else { vis = true; show(0); }
  }
  document.addEventListener('DOMContentLoaded', function () { scen(); freed(); navpanel(); fab(); support(); clock(); snow(); rotate(); reveal(); tilt(); parallax(); });
})();
