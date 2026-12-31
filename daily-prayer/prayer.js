(function () {
  'use strict';
  var B = document.body, LIVE = B.getAttribute('data-live') === '1', CODE = B.getAttribute('data-count') || '';
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  /* wording that changes by itself after the Grand Opening */
  $$('[data-until]').forEach(function (e) { e.hidden = Date.now() >= Date.parse(e.getAttribute('data-until')); });
  $$('[data-from]').forEach(function (e) { e.hidden = Date.now() < Date.parse(e.getAttribute('data-from')); });
  /* today's date in Eastern time, YYYY-MM-DD */
  var p = {}; new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit' }).formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
  var today = p.year + '-' + p.month + '-' + p.day;

  /* ---------- counting: off until the church has a GoatCounter code (tools/prayers-status.json) ---------- */
  var queue = [];
  function count(name, title) {
    if (!CODE) return;
    var v = { path: name, title: title, event: true };
    if (window.goatcounter && window.goatcounter.count) window.goatcounter.count(v); else queue.push(v);
  }
  if (CODE) {
    var s = document.createElement('script'); s.async = true; s.src = 'https://gc.zgo.at/count.js';
    s.setAttribute('data-goatcounter', 'https://' + CODE + '.goatcounter.com/count');
    s.onload = function () { queue.forEach(function (v) { window.goatcounter.count(v); }); queue = []; };
    document.head.appendChild(s);
  }

  /* ---------- share buttons ---------- */
  var st = $('.status');
  function say(t) { if (!st) return; st.textContent = t; clearTimeout(say.t); say.t = setTimeout(function () { st.textContent = ''; }, 6000); }
  function wire(box) {
    var day = box.getAttribute('data-day'), title = box.getAttribute('data-title');
    var url = 'https://believerscm.org/daily-prayer/' + day + '/?s=1', text = 'Daily Prayer: ' + title;
    var sh = $('[data-share]', box), tx = $('[data-text]', box), cp = $('[data-copylink]', box), dl = $('[data-dl]', box);
    sh.hidden = !navigator.share;
    sh.onclick = function () { navigator.share({ title: text, text: text, url: url }).then(function () { count('share-' + day, 'Shared: ' + title); }).catch(function () {}); };
    tx.href = 'sms:?&body=' + encodeURIComponent(text + '\n' + url);
    tx.onclick = function () { count('text-' + day, 'Text button: ' + title); };
    cp.onclick = function () {
      function bad() { say('Copy failed. The link is ' + url); }
      if (!navigator.clipboard) return bad();
      navigator.clipboard.writeText(url).then(function () { say('Link copied. Paste it in a text, email, or post.'); count('copy-' + day, 'Copied link: ' + title); }, bad);
    };
    dl.onclick = function () { count('card-' + day, 'Downloaded card: ' + title); };
  }

  /* ---------- a single prayer page ---------- */
  var one = $('[data-one]');
  if (one) {
    wire($('[data-actions]', one));
    if (/[?&]s=1/.test(location.search)) count('opened-from-share-' + one.getAttribute('data-one'), 'Opened from a shared link');
    $$('[data-goto]').forEach(function (a) { if (LIVE && a.getAttribute('data-goto') > today) a.hidden = true; });
    return;
  }

  /* ---------- today's prayer + catalog ---------- */
  var items = $$('[data-d]'), open = items.filter(function (i) { return !LIVE || i.getAttribute('data-d') <= today; });
  items.forEach(function (i) { i.hidden = open.indexOf(i) < 0; });
  var data = JSON.parse($('#prayers').textContent), hero = $('#today');
  var cur = data.filter(function (r) { return r.d <= today; }).pop() || (LIVE ? null : data[0]);
  if (cur) {
    $('[data-label]', hero).textContent = cur.d === today ? 'Today\u2019s prayer' : LIVE ? 'Latest prayer' : 'Preview of the first prayer';
    $('time', hero).textContent = cur.l; $('time', hero).setAttribute('datetime', cur.d);
    $('h2', hero).textContent = cur.t; $('blockquote p', hero).textContent = '\u201c' + cur.v + '\u201d'; $('cite', hero).textContent = cur.r + ' (KJV)';
    $('.prayer', hero).textContent = cur.p;
    var im = $('img', hero); im.src = '../img/prayers/BCM-Daily-Prayer-' + cur.d + '.jpg?v=3'; im.alt = 'Daily prayer card for ' + cur.l + ': ' + cur.t + '.';
    var ac = $('[data-actions]', hero); ac.setAttribute('data-day', cur.d); ac.setAttribute('data-title', cur.t); $('[data-dl]', ac).href = im.src;
    wire(ac); hero.hidden = false;
  } else { $('#soon').hidden = false; }

  var q = $('#find'), out = $('#found'), none = $('#none');
  function filter() {
    var w = q.value.trim().toLowerCase(), n = 0;
    open.forEach(function (i) { var ok = !w || i.getAttribute('data-find').indexOf(w) > -1; i.hidden = !ok; if (ok) n++; });
    $$('.month').forEach(function (m) { m.hidden = !$('[data-d]:not([hidden])', m); });
    out.textContent = w ? n + (n === 1 ? ' prayer found' : ' prayers found') : '';
    none.hidden = !(w && !n);
  }
  q.addEventListener('input', filter); filter();
  $('#catalog').hidden = !open.length;
})();
