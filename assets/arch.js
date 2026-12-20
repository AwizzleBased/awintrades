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

/* How I Trade: tapping a setup hides the other three and opens it across the grid, flipped to its steps.
   Flip back brings all four back. Without this script the cells are plain links to each section. */
(function () {
  var table = document.querySelector('.hw-mx');
  if (!table) return;
  var cards = table.querySelectorAll('.hw-fc');
  if (!cards.length) return;
  var calm = !document.documentElement.classList.contains('ar-motion');
  var busy = false;
  function later(fn, ms) { setTimeout(fn, calm ? 0 : ms); }
  function face(card, on) {
    var front = card.querySelector('.hw-fc-front'), back = card.querySelector('.hw-fc-back');
    card.classList.toggle('is-flipped', on);
    front.setAttribute('aria-expanded', on ? 'true' : 'false');
    front.inert = on; back.inert = !on;
    back.setAttribute('aria-hidden', on ? 'false' : 'true');
  }
  function open(card, now) {
    if (busy) return; busy = true;
    var wasCalm = calm; if (now) calm = true;
    var td = card.closest('td'), h = table.offsetHeight;
    td.classList.add('is-chosen'); td.parentNode.classList.add('has-chosen');
    table.classList.add('is-open');
    later(function () {
      table.classList.add('is-solo'); td.colSpan = 3; card.style.minHeight = h + 'px';
      void card.offsetHeight;
      face(card, true);
      card.querySelector('.hw-fc-flip').focus({ preventScroll: true });
      var top = table.getBoundingClientRect().top;
      if (now || top < 0) table.scrollIntoView({ block: 'start' });
      later(function () { busy = false; }, 600);
      calm = wasCalm;
    }, 260);
  }
  function close(card) {
    if (busy) return; busy = true;
    var td = card.closest('td');
    face(card, false);
    later(function () {
      table.classList.remove('is-solo'); td.colSpan = 1; card.style.minHeight = '';
      void table.offsetHeight;
      table.classList.remove('is-open');
      if (table.getBoundingClientRect().top < 0) table.scrollIntoView({ block: 'start' });
      card.querySelector('.hw-fc-front').focus({ preventScroll: true });
      later(function () { td.classList.remove('is-chosen'); td.parentNode.classList.remove('has-chosen'); busy = false; }, 260);
    }, 600);
  }
  cards.forEach(function (card) {
    var front = card.querySelector('.hw-fc-front'), back = card.querySelector('.hw-fc-back');
    back.hidden = false;
    front.setAttribute('role', 'button');
    face(card, false);
    front.addEventListener('click', function (e) { e.preventDefault(); open(card); });
    front.addEventListener('keydown', function (e) { if (e.key === ' ') { e.preventDefault(); open(card); } });
    card.querySelector('.hw-fc-flip').addEventListener('click', function () { close(card); });
    back.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(card); });
  });
  // move each full breakdown into the back of its card, and hide the long sections below
  table.querySelectorAll('.hw-fc-body[data-for]').forEach(function (body) {
    var sec = document.getElementById(body.getAttribute('data-for'));
    if (!sec) return;
    var side = sec.closest('.hw-side');
    body.appendChild(sec);
    if (side) side.classList.add('is-moved');
  });
  table.classList.add('hw-fc-on');
  // a link to /how-i-trade/#fh2 (from Home, say) opens that card
  function fromHash() {
    var id = location.hash.slice(1), body = id && table.querySelector('.hw-fc-body[data-for="' + id + '"]');
    if (!body) return;
    var card = body.closest('.hw-fc');
    if (card.classList.contains('is-flipped')) return;
    var openOne = table.querySelector('.hw-fc.is-flipped');
    if (openOne) { busy = false; face(openOne, false); table.classList.remove('is-solo', 'is-open'); openOne.closest('td').colSpan = 1; openOne.style.minHeight = ''; table.querySelectorAll('.is-chosen, .has-chosen').forEach(function (n) { n.classList.remove('is-chosen', 'has-chosen'); }); }
    open(card, true);
  }
  fromHash();
  window.addEventListener('hashchange', fromHash);
  // the atlas locator in an open sheet: a link whose hash is already in the address bar fires no hashchange
  table.querySelectorAll('.hw-loc a').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (a.hasAttribute('aria-current')) { e.preventDefault(); return; }
      if (location.hash === a.getAttribute('href')) { e.preventDefault(); fromHash(); }
    });
  });
})();
