(function () {
  var d = document.documentElement, $ = function (id) { return document.getElementById(id); }, qa = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, fine = matchMedia('(hover: hover) and (pointer: fine)').matches;

  // ---- Reveal on scroll, with stagger for siblings
  qa('.cards,.why-list,.acc,.steps,.hero-copy').forEach(function (g) { qa('.rv', g).forEach(function (el, i) { el.style.setProperty('--d', (i * 0.09) + 's'); }); });
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' }) : null;
  qa('.rv').forEach(function (el) { if (!el.closest('.hero')) io ? io.observe(el) : el.classList.add('in'); });
  function revealHero() { qa('.hero .rv').forEach(function (el) { el.classList.add('in'); }); }
  requestAnimationFrame(revealHero);

  // ---- Stats bar: count up from 0 when the page opens
  var counters = qa('[data-count]');
  function fmt(n) { return Math.round(n).toLocaleString('en-US'); }
  if (counters.length) {
    if (reduce) counters.forEach(function (el) { el.textContent = fmt(+el.dataset.count) + (el.dataset.suffix || ''); });
    else {
      var run = function () { setTimeout(function () {
      var t0 = performance.now(), dur = 2200;
      (function tick(t) {
        var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 4);
        counters.forEach(function (el) { el.textContent = fmt(+el.dataset.count * e) + (el.dataset.suffix || ''); });
        if (p < 1) requestAnimationFrame(tick);
      })(t0);
      }, 350); };
      var bar = document.querySelector('.stats');
      if ('IntersectionObserver' in window) new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { o.disconnect(); run(); } }, { threshold: 0.5 }).observe(bar);
      else run();
    }
  }

  // ---- Header: solid after scroll; mobile menu; sticky mobile CTA
  var top = $('top'), mcta = document.querySelector('.m-cta'), quote = $('quote') || $('apply');
  function onScroll() {
    var y = window.scrollY;
    top.classList.toggle('solid', y > 40);
    var q = quote.getBoundingClientRect();
    mcta.classList.toggle('show', y > window.innerHeight * 0.8 && !(q.top < window.innerHeight && q.bottom > 0));
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var mb = $('menu-btn'), nav = $('nav');
  function setMenu(o) { nav.classList.toggle('open', o); top.classList.toggle('menu', o); mb.setAttribute('aria-expanded', o); document.body.style.overflow = o ? 'hidden' : ''; }
  mb.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });

  // ---- Subtle hero parallax, magnetic button, card tilt (no cursor glow)
  if (fine && !reduce) {
    var hero = document.querySelector('.hero'), art = document.querySelector('.hero-art');
    if (hero && art) hero.addEventListener('mousemove', function (e) {
      var x = e.clientX / innerWidth - 0.5, y = e.clientY / innerHeight - 0.5;
      art.style.transform = 'translate(' + (x * -18) + 'px,' + (y * -14) + 'px)';
    });
    qa('.mag').forEach(function (b) {
      b.addEventListener('mousemove', function (e) { var r = b.getBoundingClientRect(); b.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * 0.18) + 'px,' + ((e.clientY - r.top - r.height / 2) * 0.3) + 'px)'; });
      b.addEventListener('mouseleave', function () { b.style.transform = ''; });
    });
    qa('.tilt').forEach(function (c) {
      c.addEventListener('mousemove', function (e) {
        var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        c.style.transform = 'rotateY(' + ((x - 0.5) * 10) + 'deg) rotateX(' + ((0.5 - y) * 8) + 'deg) translateY(-6px)';
      });
      c.addEventListener('mouseleave', function () { c.style.transform = ''; });
    });
  }

  // ---- Light / dark theme (dark is the default)
  var tb = $('theme-btn');
  function setThemeLabel() { tb.setAttribute('aria-label', d.dataset.theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme'); }
  setThemeLabel();
  tb.addEventListener('click', function () {
    d.dataset.theme = d.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('ff-theme', d.dataset.theme); } catch (e) {}
    setThemeLabel();
  });

  // ---- Products dropdown (click/tap; hover also works on desktop)
  qa('.dd-btn').forEach(function (b) {
    b.addEventListener('click', function () { var o = b.parentNode.classList.toggle('open'); b.setAttribute('aria-expanded', o); });
  });
  document.addEventListener('click', function (e) { qa('.dd.open').forEach(function (dd) { if (!dd.contains(e.target)) { dd.classList.remove('open'); dd.querySelector('.dd-btn').setAttribute('aria-expanded', 'false'); } }); });

  if ($('qform')) (function () {
  // ---- Quote form: multi-step, prefill from plan buttons
  var form = $('qform'), steps = qa('.qf', form), tabs = qa('.qf-steps span', form), cur = 0;
  function go(i) {
    cur = i; steps.forEach(function (s, j) { s.classList.toggle('on', j === i); }); tabs.forEach(function (t, j) { t.classList.toggle('on', j <= i); });
    var f = steps[i].querySelector('input:not([type=radio]),select'); if (f && fine) f.focus({ preventScroll: true });
  }
  qa('[data-next]', form).forEach(function (b) { b.addEventListener('click', function () { go(cur + 1); }); });
  qa('[data-back]', form).forEach(function (b) { b.addEventListener('click', function () { go(cur - 1); }); });
  function pickPlan(p) { qa('input[name=coverage]', form).forEach(function (r) { r.checked = r.value === p; }); go(0); }
  qa('[data-plan]').forEach(function (a) { a.addEventListener('click', function () { pickPlan(a.dataset.plan); }); });
  form.phone.addEventListener('input', function () {
    var v = form.phone.value.replace(/\D/g, '').replace(/^1/, '').slice(0, 10);
    form.phone.value = v.length > 6 ? '(' + v.slice(0, 3) + ') ' + v.slice(3, 6) + '-' + v.slice(6) : v.length > 3 ? '(' + v.slice(0, 3) + ') ' + v.slice(3) : v;
  });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = $('qerr'), okN = form.name.value.trim().length > 1, okP = form.phone.value.replace(/\D/g, '').length === 10,
        okE = !form.email.value.trim() || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email.value.trim()), okC = form.consent.checked;
    form.name.classList.toggle('bad', !okN); form.phone.classList.toggle('bad', !okP); form.email.classList.toggle('bad', !okE);
    if (!(okN && okP && okE && okC)) { err.textContent = !okN || !okP ? 'Please add your name and a 10-digit phone number.' : !okE ? 'Please check your email address.' : 'Please check the box so we can contact you about your quote.'; err.hidden = false; return; }
    err.hidden = true;
    var b = form.querySelector('[type=submit]'); b.disabled = true; b.textContent = 'Sending…';
    fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() })
      .then(function (r) { if (!r.ok) throw 0; steps.forEach(function (s) { s.classList.remove('on'); }); form.querySelector('.qf-steps').hidden = true; var dn = $('qdone'); dn.hidden = false; dn.focus(); })
      .catch(function () { b.disabled = false; b.textContent = 'Get my free quote'; err.textContent = "That didn't go through. Please try again."; err.hidden = false; });
  });

  // ---- Find-my-fit quiz
  var qs = qa('.q-step'), ans = [], bar = $('q-bar');
  function qShow(i) { qs.forEach(function (s, j) { s.classList.toggle('on', j === i); }); bar.style.width = (i / 3 * 100) + '%'; }
  qa('.q-opts button').forEach(function (b) {
    b.addEventListener('click', function () {
      var i = +b.closest('.q-step').dataset.step; ans[i] = b.dataset.v;
      if (i < 2) return qShow(i + 1);
      var age = ans[0], goal = ans[1], bud = ans[2], plan, why;
      if (goal === 'final' || (age === 'senior' && goal !== 'build')) { plan = 'Final Expense'; why = 'You want your final costs handled so your family isn’t left with the bill. Final expense gives lifelong coverage with fixed premiums, often with no medical exam.'; }
      else if (goal === 'build' && bud !== 'low') { plan = 'Indexed Universal Life'; why = 'You want coverage for life that can also build cash value over time. An IUL combines a lifelong death benefit with index-linked growth and a 0% floor.'; }
      else if (goal === 'build') { plan = 'Final Expense'; why = 'For lifelong coverage on a smaller budget, a final expense whole life policy is often the best fit. Ask your agent about IUL as your budget grows.'; }
      else { plan = 'Term Life'; why = 'You want to protect your income and your home while people depend on you. Term life gives the most coverage for your dollar for 10, 20 or 30 years.'; }
      $('q-plan').textContent = plan; $('q-why').textContent = why; $('q-go').dataset.plan = plan;
      qShow(3);
    });
  });
  $('q-go').addEventListener('click', function () { pickPlan(this.dataset.plan); });
  $('q-again').addEventListener('click', function () { ans = []; qShow(0); });

  // ---- Coverage calculator with animated total
  var ids = ['inc', 'yrs', 'mort', 'debt', 'fin', 'have'], k = {}, shown = 0, raf;
  ids.forEach(function (n) { k[n] = $('k-' + n); });
  var money = function (v) { return '$' + Math.round(v).toLocaleString(); };
  function fill(el) { el.style.setProperty('--p', ((el.value - el.min) / (el.max - el.min) * 100) + '%'); }
  function calc() {
    var v = {}; ids.forEach(function (n) { v[n] = +k[n].value; fill(k[n]); });
    $('v-inc').textContent = money(v.inc); $('v-yrs').textContent = v.yrs + ' yrs'; $('v-mort').textContent = money(v.mort);
    $('v-debt').textContent = money(v.debt); $('v-fin').textContent = money(v.fin); $('v-have').textContent = money(v.have);
    var parts = [v.inc * v.yrs, v.mort, v.debt, v.fin], gross = parts.reduce(function (a, b) { return a + b; }, 0), need = Math.max(0, gross - v.have);
    qa('#k-stack i').forEach(function (b, i) { b.style.width = gross ? (parts[i] / gross * 100) + '%' : '0'; });
    var start = shown, t0 = performance.now(); cancelAnimationFrame(raf);
    (function step(t) { var p = Math.min(1, (t - t0) / 450); p = 1 - Math.pow(1 - p, 3); shown = start + (need - start) * p; $('k-total').textContent = money(Math.round(shown / 1000) * 1000); if (p < 1) raf = requestAnimationFrame(step); })(t0);
    var go = $('k-go'); go.dataset.amount = need;
  }
  ids.forEach(function (n) { k[n].addEventListener('input', calc); }); calc();
  $('k-go').addEventListener('click', function () {
    var n = +this.dataset.amount, sel = form.amount;
    sel.selectedIndex = n === 0 ? 0 : n < 25000 ? 1 : n <= 100000 ? 2 : n <= 500000 ? 3 : 4;
    pickPlan(n > 100000 ? 'Term Life' : 'Final Expense');
  });

  })();

  // ---- How-it-works progress line
  var stepsEl = $('steps');
  if (!stepsEl) {} else if (io) new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { stepsEl.classList.add('go'); $('track-fill').style.width = '100%'; o.disconnect(); } }, { threshold: 0.4 }).observe(stepsEl);
  else { stepsEl.classList.add('go'); }

  // ---- Agent commission calculator
  // advance = monthly premium x 12 x 75% x commission level (= 9 months upfront); months 10-12 pay 1 month each
  if ($('e-prem')) {
    var ep = $('e-prem'), ec = $('e-comm'), ed = $('e-deals'), shownAdv = 0, shownMo = 0, rafE;
    var usd = function (v, c) { return '$' + v.toLocaleString('en-US', { minimumFractionDigits: c ? 2 : 0, maximumFractionDigits: c ? 2 : 0 }); };
    var paint = function (el) { el.style.setProperty('--p', ((el.value - el.min) / (el.max - el.min) * 100) + '%'); };
    var earn = function () {
      [ep, ec, ed].forEach(paint);
      var prem = +ep.value, comm = +ec.value / 100, deals = +ed.value;
      var annual = prem * 12 * comm, adv = annual * 0.75, month = prem * comm;
      $('e-prem-v').textContent = usd(prem); $('e-comm-v').textContent = ec.value + '%'; $('e-deals-v').textContent = deals;
      $('e-formula').textContent = usd(prem) + ' × 12 × 75% × ' + ec.value + '% commission';
      $('e-r-adv').textContent = usd(adv, true); $('e-r-m10').textContent = $('e-r-m11').textContent = $('e-r-m12').textContent = usd(month, true);
      $('e-r-tot').textContent = usd(annual, true);
      $('e-p-deals').textContent = deals; var mo = Math.round(adv * deals * 52 / 12);
      var from = shownAdv, fromMo = shownMo, t0 = performance.now(); cancelAnimationFrame(rafE);
      (function step(t) { var p = Math.min(1, (t - t0) / 400); p = 1 - Math.pow(1 - p, 3); shownAdv = from + (adv - from) * p; shownMo = fromMo + (mo - fromMo) * p; $('e-adv').textContent = usd(shownAdv, true); $('e-p-month').textContent = usd(Math.round(shownMo)); if (p < 1) rafE = requestAnimationFrame(step); })(t0);
    };
    [ep, ec, ed].forEach(function (el) { el.addEventListener('input', earn); }); earn();
  }

  // ---- Careers application (multipart so a resume can be attached)
  var cf = $('cform');
  if (cf) {
    cf.phone.addEventListener('input', function () {
      var v = cf.phone.value.replace(/\D/g, '').replace(/^1/, '').slice(0, 10);
      cf.phone.value = v.length > 6 ? '(' + v.slice(0, 3) + ') ' + v.slice(3, 6) + '-' + v.slice(6) : v.length > 3 ? '(' + v.slice(0, 3) + ') ' + v.slice(3) : v;
    });
    qa('[data-role]').forEach(function (a) { a.addEventListener('click', function () { cf.role.value = a.dataset.role; }); });
    cf.addEventListener('submit', function (e) {
      e.preventDefault();
      var err = $('cerr'), okN = cf.name.value.trim().length > 1, okE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(cf.email.value.trim()), okP = cf.phone.value.replace(/\D/g, '').length === 10;
      var file = cf.resume.files[0], okF = !file || file.size < 8 * 1024 * 1024;
      cf.name.classList.toggle('bad', !okN); cf.email.classList.toggle('bad', !okE); cf.phone.classList.toggle('bad', !okP);
      if (!(okN && okE && okP && okF)) { err.textContent = !okF ? 'Please attach a resume under 8 MB.' : 'Please add your name, a valid email and a 10-digit phone number.'; err.hidden = false; return; }
      err.hidden = true;
      var b = cf.querySelector('[type=submit]'); b.disabled = true; b.textContent = 'Sending…';
      fetch('/', { method: 'POST', body: new FormData(cf) })
        .then(function (r) { if (!r.ok) throw 0; qa('.cf-body', cf).forEach(function (el) { el.hidden = true; }); var dn = $('cdone'); dn.hidden = false; dn.focus(); })
        .catch(function () { b.disabled = false; b.textContent = 'Submit application'; err.textContent = "That didn't go through. Please try again."; err.hidden = false; });
    });
    var fileIn = cf.resume, fileLbl = $('file-name');
    fileIn.addEventListener('change', function () { fileLbl.textContent = fileIn.files[0] ? fileIn.files[0].name : 'No file chosen'; });
  }

  // ---- FAQ: one open at a time
  qa('.acc details').forEach(function (dt) { dt.addEventListener('toggle', function () { if (dt.open) qa('.acc details').forEach(function (o) { if (o !== dt) o.open = false; }); }); });
})();
