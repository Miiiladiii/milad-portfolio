/* نمایش پست‌های اینستاگرام: فیلتر و نمایش بزرگ */
(function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var cards = Array.prototype.slice.call(document.querySelectorAll('.igc'));
  var lb = $('#iglb'); if (!lb || !cards.length) return;
  var img = $('#iglb-i'), cnt = $('#iglb-c'), nx = $('.ignx'), pv = $('.igpv'), cur = null, imgs = [], idx = 0;
  var wa = document.querySelector('.contact a[href^="https://wa.me"]');

  document.querySelectorAll('.ig-chip').forEach(function (c) {
    c.onclick = function () {
      document.querySelectorAll('.ig-chip').forEach(function (x) { x.classList.toggle('on', x === c); });
      var f = c.getAttribute('data-f');
      cards.forEach(function (k) { k.hidden = !!f && (k.getAttribute('data-tags') || '').split('|').indexOf(f) < 0; });
    };
  });
  function show() { img.src = imgs[idx]; nx.hidden = pv.hidden = imgs.length < 2; cnt.style.display = imgs.length < 2 ? 'none' : ''; cnt.textContent = (idx + 1) + ' / ' + imgs.length; }
  function open(c) {
    cur = c; imgs = JSON.parse(c.getAttribute('data-images')); idx = 0;
    $('#iglb-cap').textContent = c.getAttribute('data-caption') || ''; $('#iglb-d').textContent = c.getAttribute('data-date');
    $('#iglb-ig').href = c.getAttribute('data-link');
    var b = $('#iglb-wa'); if (wa) { b.hidden = false; b.href = wa.getAttribute('href') + '?text=' + encodeURIComponent('سلام، درباره‌ی این پست سوال دارم:\n' + c.getAttribute('data-link')); } else b.hidden = true;
    lb.hidden = false; document.body.style.overflow = 'hidden'; show(); $('.iglb-x').focus();
  }
  function close() { lb.hidden = true; document.body.style.overflow = ''; if (cur) cur.focus(); }
  function step(d) { if (imgs.length > 1) { idx = (idx + d + imgs.length) % imgs.length; show(); } }
  function jump(d) { var v = cards.filter(function (k) { return !k.hidden; }), i = v.indexOf(cur); if (i > -1 && v.length > 1) open(v[(i + d + v.length) % v.length]); }
  cards.forEach(function (c) { c.onclick = function () { open(c); }; c.onkeydown = function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(c); } }; });
  $('.iglb-x').onclick = close; lb.onclick = function (e) { if (e.target === lb) close(); };
  nx.onclick = function () { step(1); }; pv.onclick = function () { step(-1); };
  document.addEventListener('keydown', function (e) {
    if (lb.hidden) return;
    if (e.key === 'Escape') close(); else if (e.key === 'ArrowLeft') step(1); else if (e.key === 'ArrowRight') step(-1); else if (e.key === 'ArrowUp') jump(-1); else if (e.key === 'ArrowDown') jump(1);
  });
  var sx = 0; img.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
  img.addEventListener('touchend', function (e) { var d = e.changedTouches[0].clientX - sx; if (Math.abs(d) > 50) step(d < 0 ? 1 : -1); });
})();
