/* Awin Trades · Market Architecture: shared behaviour for the non-journal pages.
   - phone menu
   - scroll reveals ([data-reveal]) and drawn charts (.ar-draw), only when motion is allowed
   Pages add their own small scripts inline, after this file loads (use defer or DOMContentLoaded). */
(function () {
  var b = document.querySelector('.ar-menu'), n = document.querySelector('.ar-nav');
  if (b && n) {
    b.addEventListener('click', function () {
      var open = b.getAttribute('aria-expanded') !== 'true';
      b.setAttribute('aria-expanded', String(open));
      n.classList.toggle('is-open', open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && n.classList.contains('is-open')) { b.click(); b.focus(); }
    });
  }

  var mq = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : null;
  var root = document.documentElement;
  var io = null;
  var targets = function () { return document.querySelectorAll('[data-reveal], .ar-draw'); };

  function mark(el) {
    el.classList.add('is-in');
    if (el.classList.contains('ar-draw')) el.querySelectorAll('[pathLength]').forEach(function (p) { p.classList.add('is-in'); });
  }
  function showAll() { targets().forEach(mark); }

  function start() {
    if (!('IntersectionObserver' in window) || (mq && mq.matches)) { root.classList.remove('ar-motion'); showAll(); return; }
    root.classList.add('ar-motion');
    io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { mark(e.target); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -10% 0px', threshold: 0.12 });
    targets().forEach(function (el) { if (!el.classList.contains('is-in')) io.observe(el); });
  }

  start();
  if (mq) {
    var onChange = function () { if (mq.matches) { if (io) io.disconnect(); root.classList.remove('ar-motion'); showAll(); } };
    if (mq.addEventListener) mq.addEventListener('change', onChange); else if (mq.addListener) mq.addListener(onChange);
  }
  /* pages can call this after adding content */
  window.arReveal = function (el) { if (io && !(mq && mq.matches)) io.observe(el); else mark(el); };
})();
