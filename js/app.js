(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia && matchMedia('(hover:hover) and (pointer:fine)').matches;

  /* ---------- data ---------- */
  var VERSES = [
    { t: 'For God so loved the world, that he gave his only begotten Son, that whosoever believeth in him should not perish, but have everlasting life.', r: 'John 3:16', big: 1 },
    { t: 'I can do all things through Christ which strengtheneth me.', r: 'Philippians 4:13' },
    { t: 'For I know the thoughts that I think toward you, saith the LORD, thoughts of peace, and not of evil, to give you an expected end.', r: 'Jeremiah 29:11' },
    { t: 'The LORD is my shepherd; I shall not want.', r: 'Psalm 23:1' },
    { t: 'Trust in the LORD with all thine heart; and lean not unto thine own understanding. In all thy ways acknowledge him, and he shall direct thy paths.', r: 'Proverbs 3:5\u20136' },
    { t: 'But they that wait upon the LORD shall renew their strength; they shall mount up with wings as eagles; they shall run, and not be weary; and they shall walk, and not faint.', r: 'Isaiah 40:31' },
    { t: 'But seek ye first the kingdom of God, and his righteousness; and all these things shall be added unto you.', r: 'Matthew 6:33', big: 1 }
  ];
  var MARQ = [
    ['I can do all things through Christ which strengtheneth me.', 'Philippians 4:13'],
    ['The LORD is my shepherd; I shall not want.', 'Psalm 23:1'],
    ['Be strong and of a good courage; be not afraid, neither be thou dismayed.', 'Joshua 1:9'],
    ['And we know that all things work together for good to them that love God.', 'Romans 8:28'],
    ['Trust in the LORD with all thine heart.', 'Proverbs 3:5'],
    ['But seek ye first the kingdom of God, and his righteousness.', 'Matthew 6:33'],
    ['Behold, I am doing a new thing; now it springs forth.', 'Isaiah 43:19 ESV'],
    ['For I know the thoughts that I think toward you, saith the LORD.', 'Jeremiah 29:11']
  ];
  var PAGES = ['home', 'story', 'pastor', 'first-lady', 'ministries', 'discipleship', 'watch', 'events', 'community', 'give', 'connect', 'news'];
  /* Paste the church's online giving link between the quotes to switch the Give button on. */
  var GIVE_URL = '';
  /* Sunday worship: 10:00 AM Eastern. Add dates (YYYY-MM-DD) with no service to SKIP. */
  var SKIP = ['2026-12-27', '2027-01-03'];
  var HOLIDAY_NOTICE_UNTIL = Date.UTC(2027, 0, 10, 17, 0, 0); /* hide the holiday banner after Jan 10 service */
  var SERVICE_MIN = 120; /* treat the service as live for 2 hours */
  function etHour(ms) { return +new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', hour: 'numeric', hourCycle: 'h23' }).format(ms); }
  function serviceStart(y, m, d) { var t = Date.UTC(y, m, d, 15); return etHour(t) === 10 ? t : Date.UTC(y, m, d, 14); }
  function nextService(now) {
    var base = new Date(now - SERVICE_MIN * 60000);
    for (var i = 0; i < 70; i++) {
      var dt = new Date(Date.UTC(base.getUTCFullYear(), base.getUTCMonth(), base.getUTCDate() + i));
      if (dt.getUTCDay() !== 0) continue;
      var key = dt.toISOString().slice(0, 10);
      if (SKIP.indexOf(key) > -1) continue;
      var st = serviceStart(dt.getUTCFullYear(), dt.getUTCMonth(), dt.getUTCDate());
      if (st + SERVICE_MIN * 60000 > now) return st;
    }
    return null;
  }
  function fmtDay(ms) { return new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', weekday: 'long', month: 'long', day: 'numeric' }).format(ms); }

  /* ---------- build content ---------- */
  var mq = $('[data-marquee]');
  if (mq) {
    var one = MARQ.map(function (m) { return '<span>\u201c' + m[0] + '\u201d<em>' + m[1] + '</em></span><i></i>'; }).join('');
    mq.innerHTML = one + one;
  }
  var vs = $('[data-verses]');
  if (vs) {
    vs.innerHTML = VERSES.map(function (v, i) {
      return '<figure class="verse rv d' + (i % 3) + (v.big ? ' big' : '') + '" style="margin:0"><q>' + v.t + '</q><cite>' + v.r + '<span>KJV</span></cite></figure>';
    }).join('');
  }
  $$('[data-cta]').forEach(function (el) {
    el.outerHTML = '<section class="sec cta"><div class="wrap"><div class="eyebrow rv">Sundays 10:00 AM ET &middot; <span data-until="2027-01-23T20:00:00Z">Zoom &amp; YouTube</span><span data-from="2027-01-23T20:00:00Z" hidden>Union City &amp; online</span> &middot; All are welcome</div><h2 class="rv d1">Come, worship <span class="ital gold-text">with us.</span></h2><div class="row rv d2"><a class="btn gold" href="#watch" data-magnet>Worship live <span class="arr"></span></a><a class="btn line" href="#events" data-magnet>Service details</a></div></div></section>';
  });

  /* statement word splitter */
  var statements = $$('[data-statement]').map(function (el) {
    var words = [];
    function wrap(node, g) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(' ')); return; }
            var s = document.createElement('span'); s.className = 'w' + (g ? ' g' : ''); s.textContent = p; words.push(s); frag.appendChild(s);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1) { wrap(n, n.classList.contains('g')); }
      });
    }
    wrap(el, false);
    return { el: el, words: words };
  });
  function updateStatements() {
    var vh = innerHeight;
    statements.forEach(function (s) {
      if (!s.el.offsetParent) return;
      var r = s.el.getBoundingClientRect();
      var p = reduce ? 1.1 : (vh * 0.88 - r.top) / (r.height + vh * 0.3);
      var n = s.words.length;
      s.words.forEach(function (w, i) { w.classList.toggle('on', i / n < p); });
    });
  }

  /* ---------- routing ---------- */
  var current = null, io = null;
  function route() {
    var h = (location.hash || '#home').replace('#', ''), anchor = null;
    if (h === 'live') h = 'watch';
    if (PAGES.indexOf(h) < 0) {
      var el = document.getElementById(h), pg = el && el.closest('.page');
      if (pg) { anchor = el; h = pg.getAttribute('data-page'); } else h = 'home';
    }
    $$('.page').forEach(function (p) { p.classList.toggle('show', p.getAttribute('data-page') === h); });
    $$('[data-nav]').forEach(function (a) { a.classList.toggle('on', a.getAttribute('data-nav') === h); });
    if (anchor && anchor.tagName === 'DETAILS') anchor.open = true;
    if (anchor) {
      setTimeout(function () {
        var y = anchor.getBoundingClientRect().top + scrollY - 110;
        if (window.__lenis) window.__lenis.scrollTo(y, { immediate: true }); else window.scrollTo(0, y);
        anchor.focus({ preventScroll: true });
      }, 60);
    } else if (current !== h) { window.scrollTo(0, 0); }
    if (h === 'watch') $$('iframe[data-src]').forEach(function (f) { if (!f.src) f.src = f.getAttribute('data-src'); });
    var pgEl = $('.page.show h1'); if (pgEl) document.title = (h === 'home' ? '' : pgEl.textContent.trim() + ' | ') + 'Believers Choice Ministries';
    current = h;
    closeMenu();
    observeReveals();
    updateStatements();
    heroInit();
    tick();
    document.dispatchEvent(new CustomEvent('bcm:route', { detail: { page: h } }));
  }
  function observeReveals() {
    var page = $('.page.show'); if (!page) return;
    if (!('IntersectionObserver' in window)) { $$('.rv', page).forEach(function (e) { e.classList.add('in'); }); return; }
    if (!io) io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    $$('.rv:not(.in)', page).forEach(function (e) { io.observe(e); });
  }
  function heroInit() { /* hero reveals on load */ }
  addEventListener('hashchange', route);

  /* ---------- header + menu ---------- */
  var top = $('#top'), menu = $('#menu'), mb = $('#menuBtn');
  function openMenu() { menu.classList.add('open'); mb.setAttribute('aria-expanded', 'true'); document.body.style.overflow = 'hidden'; setTimeout(function () { $('#menuClose').focus(); }, 80); }
  function closeMenu(back) { var was = menu.classList.contains('open'); menu.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; if (was && back === true) mb.focus(); }
  menu.addEventListener('keydown', function (e) {
    if (e.key !== 'Tab') return;
    var f = $$('a[href],button', menu).filter(function (x) { return x.offsetParent; }), a = f[0], z = f[f.length - 1];
    if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
    else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
  });
  /* pause / play all moving backgrounds (WCAG 2.2.2). The choice is kept on this device. */
  $$('[data-still-toggle]').forEach(function (b) {
    var on = document.documentElement.classList.contains('still');
    if (on) b.textContent = 'Play motion';
    b.addEventListener('click', function () {
      try { localStorage.setItem('bcm-still', on ? '0' : '1'); } catch (e) {}
      location.reload();
    });
  });
  mb.addEventListener('click', openMenu);
  $('#menuClose').addEventListener('click', function () { closeMenu(true); });
  addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(true); });
  $$('#menu a').forEach(function (a) { a.addEventListener('click', function () { setTimeout(closeMenu, 10); }); });

  $$('[data-give]').forEach(function (b) {
    if (!GIVE_URL) return;
    b.href = GIVE_URL; b.target = '_blank'; b.rel = 'noopener';
    b.innerHTML = 'Give now <span class="arr"></span>';
    var n = $('[data-give-note]'); if (n) n.textContent = 'You will be taken to our secure giving page.';
  });


  /* ---------- email signup -> Google Sheet (tools/email-signup.gs) ---------- */
  var SIGNUP_URL = 'https://script.google.com/macros/s/AKfycbypRZ3w6jmgOmq8-SNBCOMZkVsVVqs6Gz0qpuA-zuM7bqcTCKp6LRvbq7TDlcsyMGdHaQ/exec';
  (function () {
    var f = $('[data-signup]'); if (!f) return;
    var sec = document.getElementById('stay-in-touch');
    if (!SIGNUP_URL) { if (sec) sec.hidden = true; return; }
    var st = $('#su-status'), em = $('#su-email'), fn = $('#su-first'), ln = $('#su-last'), btn = $('button[type=submit]', f), busy = false;
    function say(t, bad) { st.textContent = t; st.classList.toggle('err', !!bad); }
    f.addEventListener('submit', function (ev) {
      ev.preventDefault(); if (busy) return;
      var first = (fn.value || '').trim(), v = (em.value || '').trim();
      if (!first) { fn.setAttribute('aria-invalid', 'true'); say('Please enter your first name.', true); fn.focus(); return; }
      fn.removeAttribute('aria-invalid');
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) { em.setAttribute('aria-invalid', 'true'); say('Please enter a valid email address, like name@example.com.', true); em.focus(); return; }
      em.removeAttribute('aria-invalid');
      var ints = $$('input[name=interests]:checked', f).map(function (c) { return c.value; }).join('|');
      var ph = (f.phone.value || '').replace(/[^0-9+]/g, ''); if (ph && ph.replace(/\D/g, '').length < 10) { say('Please enter a 10-digit phone number, or leave it blank.', true); f.phone.focus(); return; }
      var body = new URLSearchParams({ first: first, last: (ln.value || '').trim(), email: v, interests: ints, phone: ph, sms_ok: (f.sms_ok.checked && ph) ? 'yes' : 'no', page: location.href.split('#')[0] + (location.hash || ''), website: f.website.value });
      busy = true; btn.disabled = true; say('Signing you up\u2026');
      fetch(SIGNUP_URL, { method: 'POST', body: body }).then(function (r) { return r.json(); }).then(function (d) {
        if (d && d.ok) { say('Thank you, ' + first + '! You are on the BCM email list.'); f.reset(); }
        else say('That email did not look right. Please check it and try again.', true);
      }).catch(function () {
        say('Sorry, we could not sign you up just now. Please try again, or email info@believerschoiceministries.org.', true);
      }).then(function () { busy = false; btn.disabled = false; });
    });
  })();

  /* ---------- dated content: data-until hides, data-from shows, at that moment ---------- */
  function dated() {
    var now = Date.now();
    $$('[data-until]').forEach(function (e) { e.hidden = now >= Date.parse(e.getAttribute('data-until')); });
    $$('[data-from]').forEach(function (e) { e.hidden = now < Date.parse(e.getAttribute('data-from')); });
  }
  dated(); setInterval(dated, 60000);
  $$('[data-year]').forEach(function (e) { e.textContent = new Date().getFullYear(); });

  /* ---------- prayer partner + membership forms: open the visitor's own email app, message filled in ---------- */
  var CHURCH_EMAIL = 'info@believerschoiceministries.org';
  /* outreach buttons pre-pick the topic in the outreach form */
  $$('[data-topic]').forEach(function (a) {
    a.addEventListener('click', function () { $('#or-topic').value = a.getAttribute('data-topic').replace(/\u2019/g, "'"); });
  });
  /* same-page anchors clicked twice still open and scroll */
  $$('a[href^="#program-"],a[href="#outreach-form"],a[href="#outreach-programs"]').forEach(function (a) {
    a.addEventListener('click', function () { if (location.hash === a.getAttribute('href')) setTimeout(route, 0); });
  });
  $$('[data-mailform]').forEach(function (f) {
    var out = $('.ask-done', f);
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var bad = null, why = '';
      $$('input,textarea,select', f).forEach(function (i) {
        i.removeAttribute('aria-invalid');
        var v = i.value.trim();
        if (!bad && i.required && !v) { bad = i; why = 'Please fill in: ' + f.querySelector('label[for="' + i.id + '"]').textContent + '.'; }
        else if (!bad && i.type === 'email' && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) { bad = i; why = 'Please check the email address, or leave it blank.'; }
      });
      if (bad) { bad.setAttribute('aria-invalid', 'true'); out.textContent = why; bad.focus(); return; }
      var lines = [];
      new FormData(f).forEach(function (v, k) { if (String(v).trim()) lines.push(k + ': ' + String(v).trim()); });
      var subject = f.getAttribute('data-mailform'), body = lines.join('\n');
      out.innerHTML = '<p><b>One more step: press Send in your email app.</b> Your message to BCM is written and ready.</p><p>Email app did not open? Copy the message and send it to <b>' + CHURCH_EMAIL + '</b>.</p><button type="button" class="btn line sm">Copy my message</button>';
      $('button', out).addEventListener('click', function () {
        var b = this;
        if (navigator.clipboard) navigator.clipboard.writeText('To: ' + CHURCH_EMAIL + '\nSubject: ' + subject + '\n\n' + body).then(function () { b.textContent = 'Copied'; }, function () { b.textContent = 'Copy failed'; });
        else b.textContent = 'Copy failed';
      });
      location.href = 'mailto:' + CHURCH_EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    });
  });

  /* ---------- daily prayer: home spot and links appear once it is live ---------- */
  if (window.fetch && location.protocol !== 'file:') fetch('daily-prayer/today.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (t) {
    if (!t.live) return;
    var p = {}; new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit' }).formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
    var now = p.year + '-' + p.month + '-' + p.day, c = t.days.filter(function (x) { return x.d <= now; }).pop();
    $$('[data-prayer-link]').forEach(function (a) { a.hidden = false; });
    if (!c) return;
    var s = $('[data-today-prayer]');
    $('[data-tp-img]', s).src = 'img/prayers/small/' + c.d + '.jpg?v=3';
    $('[data-tp-day]', s).textContent = c.l; $('[data-tp-title]', s).textContent = c.t;
    $('[data-tp-verse]', s).textContent = '\u201c' + c.v + '\u201d ' + c.r + ' (KJV)';
    $$('[data-tp-link]', s).forEach(function (a) { a.href = 'daily-prayer/' + c.d + '/'; });
    s.hidden = false; updateStatements();
  }).catch(function () {});

  /* ---------- share the whole site ---------- */
  $$('[data-site-share]').forEach(function (b) {
    b.addEventListener('click', function () {
      var url = b.getAttribute('data-share-url') || 'https://believerscm.org/', lbl = b.getAttribute('data-share-label') || 'believerscm.org', note = b.parentNode.querySelector('.share-note');
      function say(t) { if (note) { note.textContent = t; setTimeout(function () { note.textContent = ''; }, 5000); } }
      if (navigator.share) { navigator.share({ title: b.getAttribute('data-share-title') || 'Believers Choice Ministries', text: b.getAttribute('data-share-text') || 'Worship with Believers Choice Ministries, Sundays at 10:00 AM ET.', url: url }).catch(function () {}); return; }
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { say('Link copied: ' + lbl + '. Paste it in a text, email, or post.'); }, function () { say('Share this link: ' + lbl); });
      else say('Share this link: ' + lbl);
    });
  });

  /* ---------- copy buttons ---------- */
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.getAttribute('data-copy'), note = b.parentNode.querySelector('[data-copy-note]');
      function done(ok) { if (note) { note.textContent = ok ? (b.getAttribute('data-copy-label') || 'Text') + ' copied.' : 'Copy failed. Select the text and copy it.'; setTimeout(function () { note.textContent = ''; }, 4000); } }
      if (navigator.clipboard) navigator.clipboard.writeText(v).then(function () { done(true); }, function () { done(false); });
      else done(false);
    });
  });

  /* ---------- countdown ---------- */
  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function tick() {
    var now = Date.now(), nx = nextService(now), left = nx == null ? 1 : nx - now;
    var live = nx != null && left <= 0;
    var lbl = $('[data-next-label]');
    if (lbl && nx) lbl.textContent = live ? 'We are live now' : 'Next service \u00b7 ' + fmtDay(nx) + ' \u00b7 10:00 AM ET';
    $$('[data-live-status]').forEach(function (el) {
      el.classList.toggle('on', live);
      var t = $('[data-live-text]', el); if (!t || !nx) return;
      var inPerson = now >= Date.parse('2027-01-23T20:00:00Z');
      var msg = live ? (inPerson ? 'Live now. Watch on this page.' : 'Live now. Join on Zoom or watch on YouTube.') : 'Next service: ' + fmtDay(nx) + ' at 10:00 AM ET' + (inPerson ? ', in Union City and live here' : '');
      if (t.textContent !== msg) t.textContent = msg;
    });
    if (now > HOLIDAY_NOTICE_UNTIL) $$('[data-holiday]').forEach(function (e) { e.hidden = true; });
    $$('[data-countdown]').forEach(function (c) {
      if (left <= 0) { c.innerHTML = '<div style="padding:18px 28px"><b style="font-size:26px">Live now</b><span>Worship with us</span></div>'; return; }
      var s = Math.floor(left / 1000);
      var d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60), sec = s % 60;
      c.querySelector('[data-d]').textContent = d;
      c.querySelector('[data-h]').textContent = pad(h);
      c.querySelector('[data-m]').textContent = pad(m);
      c.querySelector('[data-s]').textContent = pad(sec);
    });
  }
  setInterval(tick, 1000);

  /* ---------- scroll ---------- */
  var ticking = false;
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () {
      ticking = false;
      top.classList.toggle('solid', scrollY > 40);
      updateStatements();
      if (!reduce) $$('[data-parallax]').forEach(function (el) {
        if (!el.offsetParent) return;
        el.style.transform = 'translate3d(0,' + (scrollY * parseFloat(el.getAttribute('data-parallax'))) + 'px,0)';
      });
    });
  }
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);

  /* ---------- pointer-driven light ---------- */
  function setXY(el, e) {
    var r = el.getBoundingClientRect();
    el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
    el.style.setProperty('--my', (e.clientY - r.top) + 'px');
  }
  var mouse = { x: -999, y: -999, px: -999, py: -999, on: false };
  document.addEventListener('pointermove', function (e) {
    if (e.pointerType === 'touch') return;
    mouse.x = e.clientX; mouse.y = e.clientY; mouse.on = true;
    var t = e.target.closest ? e.target : null; if (!t) return;
    var el = t.closest('[data-lit],[data-glow],[data-shine]'); if (el) setXY(el, e);
    $$('[data-magnet]').forEach(function (b) {
      var r = b.getBoundingClientRect();
      var cx = r.left + r.width / 2, cy = r.top + r.height / 2, dx = e.clientX - cx, dy = e.clientY - cy;
      if (Math.abs(dx) < r.width * 0.8 && Math.abs(dy) < r.height * 1.4 && b.offsetParent) {
        b.style.setProperty('--bx', (dx * 0.18).toFixed(1) + 'px'); b.style.setProperty('--by', (dy * 0.28).toFixed(1) + 'px');
      } else { b.style.setProperty('--bx', '0px'); b.style.setProperty('--by', '0px'); }
    });
  }, { passive: true });

  /* ---------- cursor (cross) ---------- */
  var cur = $('#cur'), cx = -100, cy = -100, ang = 0;
  if (fine && !reduce) {
    document.body.classList.add('has-cursor');
    var lastX = 0;
    document.addEventListener('pointermove', function () { cur.style.opacity = 1; }, { once: true });
    document.addEventListener('mouseleave', function () { cur.style.opacity = 0; });
    document.addEventListener('mouseenter', function () { cur.style.opacity = 1; });
    document.addEventListener('mouseover', function (e) {
      var t = e.target;
      var hot = t.closest && t.closest('a,button,[data-hover],input,select,textarea,label');
      var img = !hot && t.closest && t.closest('[data-lit]');
      cur.classList.toggle('hot', !!hot);
      cur.classList.toggle('img', !!img);
    });
    document.addEventListener('mousedown', function () { cur.classList.add('down'); burst(mouse.x, mouse.y); });
    document.addEventListener('mouseup', function () { cur.classList.remove('down'); });
    (function loop() {
      cx += (mouse.x - cx) * 0.22; cy += (mouse.y - cy) * 0.22;
      var vx = mouse.x - cx; ang += (Math.max(-24, Math.min(24, vx * 0.6)) - ang) * 0.15;
      cur.style.transform = 'translate3d(' + cx + 'px,' + cy + 'px,0) rotate(' + ang + 'deg)';
      requestAnimationFrame(loop);
    })();
  }

  /* ---------- canvas: embers, trail, bursts ---------- */
  var cv = $('#fx'), ctx = cv.getContext('2d'), W = 0, H = 0, DPR = Math.min(2, devicePixelRatio || 1);
  var embers = [], sparks = [];
  function size() { W = innerWidth; H = innerHeight; cv.width = W * DPR; cv.height = H * DPR; ctx.setTransform(DPR, 0, 0, DPR, 0, 0); }
  size(); addEventListener('resize', function () { size(); seed(); });
  function seed() {
    embers = []; var n = Math.round(Math.min(22, W * H / 70000));
    for (var i = 0; i < n; i++) embers.push(mkEmber(true));
  }
  function mkEmber(rand) {
    return { x: Math.random() * W, y: rand ? Math.random() * H : H + 10, vx: (Math.random() - .5) * .25, vy: -(.15 + Math.random() * .45), r: .6 + Math.random() * 1.8, a: .25 + Math.random() * .6, ph: Math.random() * 6.28 };
  }
  function cross(x, y, s, a, rot) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot || 0); ctx.globalAlpha = a; ctx.fillStyle = '#f8e3a0';
    ctx.fillRect(-s * .18, -s, s * .36, s * 2); ctx.fillRect(-s * .7, -s * .45, s * 1.4, s * .36); ctx.restore();
  }
  function burst(x, y) {
    if (reduce) return;
    for (var i = 0; i < 12; i++) {
      var a = Math.random() * 6.28, sp = 1.5 + Math.random() * 4.5;
      sparks.push({ x: x, y: y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, life: 1, d: .018 + Math.random() * .02, r: 1 + Math.random() * 2, c: i % 5 === 0, rot: Math.random() * 3 });
    }
  }
  var lastSpawn = 0;
  document.addEventListener('pointermove', function (e) {
    if (reduce || e.pointerType === 'touch') return;
    var now = performance.now(); if (now - lastSpawn < 110) return; lastSpawn = now;
    var c = Math.random() < .12;
    sparks.push({ x: e.clientX + (Math.random() - .5) * 8, y: e.clientY + (Math.random() - .5) * 8, vx: (Math.random() - .5) * .8, vy: .2 + Math.random() * .8, life: 1, d: .022 + Math.random() * .02, r: c ? 5 + Math.random() * 3 : .8 + Math.random() * 1.6, c: c, rot: (Math.random() - .5) });
  }, { passive: true });
  seed();
  var run = true; document.addEventListener('visibilitychange', function () { run = !document.hidden; if (run) frame(); });
  function frame() {
    if (!run) return;
    ctx.clearRect(0, 0, W, H); ctx.globalCompositeOperation = 'lighter';
    if (!reduce && !document.documentElement.classList.contains('has-gl')) {
      for (var i = 0; i < embers.length; i++) {
        var e = embers[i]; e.ph += .02;
        var dx = e.x - mouse.x, dy = e.y - mouse.y, d2 = dx * dx + dy * dy;
        if (mouse.on && d2 < 22000) { var d = Math.sqrt(d2) || 1, f = (1 - d / 148) * 1.6; e.x += dx / d * f; e.y += dy / d * f; }
        e.x += e.vx + Math.sin(e.ph) * .22; e.y += e.vy;
        if (e.y < -10 || e.x < -10 || e.x > W + 10) { embers[i] = mkEmber(false); continue; }
        var tw = .6 + .4 * Math.sin(e.ph * 2);
        var g = ctx.createRadialGradient(e.x, e.y, 0, e.x, e.y, e.r * 4);
        g.addColorStop(0, 'rgba(255,236,170,' + (e.a * tw) + ')'); g.addColorStop(1, 'rgba(217,172,69,0)');
        ctx.fillStyle = g; ctx.beginPath(); ctx.arc(e.x, e.y, e.r * 4, 0, 6.283); ctx.fill();
      }
    }
    for (var j = sparks.length - 1; j >= 0; j--) {
      var s = sparks[j]; s.x += s.vx; s.y += s.vy; s.vy += .02; s.vx *= .985; s.life -= s.d;
      if (s.life <= 0) { sparks.splice(j, 1); continue; }
      if (s.c) cross(s.x, s.y, s.r, s.life * .9, s.rot + (1 - s.life));
      else { ctx.globalAlpha = s.life; ctx.fillStyle = '#ffe9a8'; ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, 6.283); ctx.fill(); }
    }
    ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
    requestAnimationFrame(frame);
  }
  frame();

  /* ---------- form ---------- */
  var form = $('#inviteForm');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var fn = $('#fn').value.trim(), em = $('#em').value.trim(), err = $('#formErr');
    if (!fn) { err.textContent = 'Please enter your first name.'; $('#fn').focus(); return; }
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)) { err.textContent = 'Please enter a valid email address.'; $('#em').focus(); return; }
    err.textContent = '';
    form.hidden = true;
    $('#thanksMsg').innerHTML = 'Thank you, ' + fn.replace(/[<>&]/g, '') + '. Your request is noted. We will send you the Zoom link.<br><span class="note">Preview note: this form is not yet connected to an inbox. Delivery is set up when the site goes live.</span>';
    $('#thanks').hidden = false;
    burst(innerWidth / 2, innerHeight / 2);
  });

  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-scroll]'); if (!b) return;
    var t = document.getElementById(b.getAttribute('data-scroll')); if (t) { if (window.__lenis) window.__lenis.scrollTo(t, { offset: -70 }); else t.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }
  });

  var cb = $('#copyEmail');
  if (cb) cb.addEventListener('click', function () {
    var note = $('#copyNote'), t = 'info@believerschoiceministries.org';
    function done(m) { note.textContent = m; setTimeout(function () { note.textContent = ''; }, 2500); }
    function fallback() {
      var r = document.createRange(), h = document.querySelector('#connectGrid h2'); r.selectNodeContents(h);
      var sel = getSelection(); sel.removeAllRanges(); sel.addRange(r); done('Address selected. Press copy.');
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(function () { done('Copied'); }, fallback); else fallback();
  });

  /* ---------- go ---------- */
  document.body.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (a && a.getAttribute('href') === location.hash && PAGES.indexOf(location.hash.slice(1)) > -1) { window.scrollTo({ top: 0, behavior: 'smooth' }); }
  });
  route(); onScroll();
})();
