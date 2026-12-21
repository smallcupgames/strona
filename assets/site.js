// Strona Small Cup Games: wybór języka (angielski w HTML, reszta w i18n.js), nagłówek, animacje przy przewijaniu.
(function () {
  var KEY = 'scg-lang', D = window.I18N || {}, LANGS = D._langs || [['en', 'English']];
  var codes = LANGS.map(function (l) { return l[0]; });
  function detect() {
    try { var v = localStorage.getItem(KEY); if (codes.indexOf(v) >= 0) return v; } catch (e) {}
    var list = navigator.languages || [navigator.language || 'en'];
    for (var i = 0; i < list.length; i++) {
      var c = String(list[i]).toLowerCase().slice(0, 2);
      if (codes.indexOf(c) >= 0) return c;
    }
    return 'en';
  }
  function set(lang) {
    var t = D[lang] || {};
    document.documentElement.lang = lang === 'zh' ? 'zh-Hans' : lang;
    document.querySelectorAll('[data-t]').forEach(function (el) {
      if (el.dataset.en === undefined) el.dataset.en = el.innerHTML;
      el.innerHTML = t[el.dataset.t] || el.dataset.en;
    });
    document.querySelectorAll('[data-t-alt]').forEach(function (el) {
      if (el.dataset.enAlt === undefined) el.dataset.enAlt = el.alt;
      el.alt = t[el.dataset.tAlt] || el.dataset.enAlt;
    });
    // zrzuty ekranu w języku strony: img/<język>/zrzut-N.jpg, a gdy ich brak, zostaje zwykły img/zrzut-N.jpg
    document.querySelectorAll('img[data-shot]').forEach(function (el) {
      if (!el.dataset.base) el.dataset.base = el.getAttribute('src');
      el.onerror = function () { el.onerror = null; el.src = el.dataset.base; };
      el.src = 'img/' + lang + '/' + el.dataset.shot;
    });
    var m = document.querySelector('meta[name="t-title"]');
    if (m) { if (!document.body.dataset.enTitle) document.body.dataset.enTitle = document.title; document.title = t[m.content] || document.body.dataset.enTitle; }
    var s = document.getElementById('lang'); if (s) s.value = lang;
    try { localStorage.setItem(KEY, lang); } catch (e) {}
  }
  document.addEventListener('DOMContentLoaded', function () {
    var s = document.getElementById('lang');
    if (s) {
      LANGS.forEach(function (l) { var o = document.createElement('option'); o.value = l[0]; o.textContent = l[1]; s.appendChild(o); });
      s.addEventListener('change', function () { set(s.value); });
    }
    set(detect());
    var y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
    var h = document.querySelector('header');
    var onScroll = function () { if (h) h.classList.toggle('solid', window.scrollY > 40); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
    var els = document.querySelectorAll('.rv');
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: .12 });
      els.forEach(function (el) { io.observe(el); });
    } else els.forEach(function (el) { el.classList.add('in'); });
  });
})();
