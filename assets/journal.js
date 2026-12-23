/* Month page: show one month at a time, forward old #YYYY-MM-DD links, mark today. */
(function () {
  var secs = [].slice.call(document.querySelectorAll('section.jr-month'));
  if (!secs.length) return;
  var days = [];
  try { days = JSON.parse(document.getElementById('jr-days').textContent); } catch (e) {}

  function show(month) {
    var target = secs.filter(function (s) { return s.dataset.month === month; })[0] || secs[0];
    secs.forEach(function (s) { s.hidden = s !== target; });
    return target;
  }

  function route(fromHashChange) {
    var h = decodeURIComponent(location.hash.slice(1));
    if (/^\d{4}-\d{2}-\d{2}$/.test(h)) {
      for (var i = 0; i < days.length; i++) {
        if (days[i][0] === h) { location.replace(days[i][1]); return; }
      }
      show(h.slice(0, 7));
      return;
    }
    var t = show(/^\d{4}-\d{2}$/.test(h) ? h : '');
    if (fromHashChange && t) { var hd = t.querySelector('h2'); if (hd) { hd.tabIndex = -1; hd.focus({ preventScroll: true }); } window.scrollTo(0, 0); }
  }

  route(false);
  window.addEventListener('hashchange', function () { route(true); });

  try {
    var today = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
    var c = document.querySelector('.jr-cell[data-day="' + today + '"]');
    if (c) { c.classList.add('is-today'); c.setAttribute('aria-current', 'date'); }
  } catch (e) {}
})();
