(function () {
  var d = document.documentElement, $ = function (id) { return document.getElementById(id); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Opening viewfinder (first visit in a session). Timecode runs, then the iris closes onto the site.
  if (d.classList.contains('intro')) {
    var tc = $('tc'), f = 0, done = false, ev = ['click', 'keydown', 'wheel', 'touchmove'];
    var tick = setInterval(function () { f++; var s = Math.floor(f / 24); tc.textContent = '00:00:' + String(s).padStart(2, '0') + ':' + String(f % 24).padStart(2, '0'); }, 1000 / 24);
    var out = function () {
      if (done) return; done = true; clearTimeout(t); clearInterval(tick);
      ev.forEach(function (n) { window.removeEventListener(n, out); });
      d.classList.add('intro-out');
      setTimeout(function () { d.classList.remove('intro', 'intro-out'); }, reduce ? 300 : 1000);
    };
    var t = setTimeout(out, reduce ? 900 : 3300);
    setTimeout(function () { if (!done) ev.forEach(function (n) { window.addEventListener(n, out, { passive: true }); }); }, 300);
  }

  // Hero monitor: cycle through sample shots with a running timecode
  var scenes = document.querySelectorAll('.screen .scene'), labels = [['Grand opening', 'Drone · Motor City Ice'], ['Content day', 'Hi-Lite Fresh Market'], ['Realtor brand video', 'Real estate'], ['Holiday Lights promo', 'Tapper\u2019s'], ['This or That', 'Birmingham Edition']];
  var si = 0, sbar = $('scene-bar'), htc = $('htc'), hf = 0;
  function show(n) {
    scenes[si].classList.remove('on'); si = n % scenes.length; scenes[si].classList.add('on');
    $('scene-t').textContent = labels[si][0]; $('scene-s').textContent = labels[si][1];
    sbar.classList.remove('run'); void sbar.offsetWidth; sbar.classList.add('run');
  }
  if (scenes.length) {
    sbar.classList.add('run');
    if (!reduce) { setInterval(function () { show(si + 1); }, 3200); setInterval(function () { hf++; htc.textContent = '00:00:' + String(Math.floor(hf / 24) % 60).padStart(2, '0') + ':' + String(hf % 24).padStart(2, '0'); }, 1000 / 24); }
  }

  // Reveal on scroll
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' }) : null;
  document.querySelectorAll('.rv').forEach(function (el) { io ? io.observe(el) : el.classList.add('in'); });

  // Header border on scroll; mobile menu
  var bar = $('top-bar'); var onS = function () { bar.classList.toggle('scrolled', window.scrollY > 8); }; window.addEventListener('scroll', onS, { passive: true }); onS();
  var mb = $('menu-btn'), nav = $('nav');
  mb.addEventListener('click', function () { var o = nav.classList.toggle('open'); mb.setAttribute('aria-expanded', o); });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) { nav.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); } });

  // Portfolio filter
  document.querySelectorAll('.chip').forEach(function (c) {
    c.addEventListener('click', function () {
      document.querySelectorAll('.chip').forEach(function (x) { x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
      document.querySelectorAll('#reel .tile').forEach(function (t) { t.classList.toggle('out', c.dataset.f !== 'all' && t.dataset.cat !== c.dataset.f); });
    });
  });

  // Package buttons pre-select the package
  var pkg = $('f-pkg');
  document.querySelectorAll('[data-pkg]').forEach(function (a) { a.addEventListener('click', function () { pkg.value = a.dataset.pkg; }); });
  var dt = $('f-date'); var now = new Date(); now.setMinutes(now.getMinutes() - now.getTimezoneOffset()); dt.min = now.toISOString().slice(0, 10);

  // Inquiry form → Netlify Forms
  var form = $('inquiry');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var ok = form.name.value.trim() && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email.value.trim()) && form.phone.value.replace(/\D/g, '').length >= 10 && form.message.value.trim();
    $('f-err').hidden = !!ok; if (!ok) return;
    var b = form.querySelector('button[type=submit]'); b.disabled = true; b.firstChild.textContent = 'Sending… ';
    fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() })
      .then(function (r) { if (!r.ok) throw 0; form.hidden = true; var s = $('sent'); s.hidden = false; s.focus(); })
      .catch(function () { b.disabled = false; b.firstChild.textContent = 'Send request '; var er = $('f-err'); er.textContent = "That didn't send. Please try again."; er.hidden = false; });
  });
})();
