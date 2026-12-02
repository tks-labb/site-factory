(function () {
  var $ = function (id) { return document.getElementById(id); }, qa = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var PHONE = '(734) 560-0582', TEL = 'tel:+17345600582';

  // Reveal on scroll
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -6% 0px' }) : null;
  qa('.rv').forEach(function (el) { io ? io.observe(el) : el.classList.add('in'); });

  // Header shadow, mobile menu, services dropdown
  var bar = $('top-bar'), onS = function () { bar.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onS, { passive: true }); onS();
  var mb = $('menu-btn'), nav = $('nav');
  function setMenu(o) { if (o) nav.style.setProperty('--navtop', bar.getBoundingClientRect().bottom + 'px'); nav.classList.toggle('open', o); mb.setAttribute('aria-expanded', o); document.body.style.overflow = o ? 'hidden' : ''; document.body.classList.toggle('menu-open', o); }
  mb.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  qa('.dd-btn').forEach(function (b) {
    b.addEventListener('click', function () { var o = b.parentNode.classList.toggle('open'); b.setAttribute('aria-expanded', o); });
  });
  document.addEventListener('click', function (e) { qa('.dd.open').forEach(function (d) { if (!d.contains(e.target)) { d.classList.remove('open'); d.querySelector('.dd-btn').setAttribute('aria-expanded', 'false'); } }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setMenu(false); qa('.dd.open').forEach(function (d) { d.classList.remove('open'); }); } });

  // Booking form helpers
  var form = document.querySelector('form.bform');
  function prefill(service, msg, urgent) {
    if (!form) return;
    if (service) { var sel = form.service; for (var i = 0; i < sel.options.length; i++) if (sel.options[i].text === service) sel.selectedIndex = i; }
    if (msg) form.message.value = msg;
    form.urgent.checked = !!urgent;
  }
  var pageSvc = { heating: 'Heating / furnace', cooling: 'Cooling / AC', plumbing: 'Plumbing', refrigeration: 'Commercial refrigeration', commercial: 'Commercial HVAC', emergency: 'Emergency' }[document.documentElement.dataset.page];
  if (pageSvc) prefill(pageSvc);
  qa('[data-svc]').forEach(function (a) { a.addEventListener('click', function () { prefill(pageSvc, 'I need help with: ' + a.dataset.svc); }); });

  if (form) {
    form.phone.addEventListener('input', function () {
      var d = form.phone.value.replace(/\D/g, '').replace(/^1/, '').slice(0, 10);
      form.phone.value = d.length > 6 ? '(' + d.slice(0, 3) + ') ' + d.slice(3, 6) + '-' + d.slice(6) : d.length > 3 ? '(' + d.slice(0, 3) + ') ' + d.slice(3) : d;
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var nameOk = form.name.value.trim().length > 1, phoneOk = form.phone.value.replace(/\D/g, '').length === 10;
      var emailOk = !form.email.value.trim() || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email.value.trim());
      form.name.classList.toggle('bad', !nameOk); form.phone.classList.toggle('bad', !phoneOk); form.email.classList.toggle('bad', !emailOk);
      var err = form.querySelector('.err');
      if (!(nameOk && phoneOk && emailOk)) { err.textContent = !emailOk && nameOk && phoneOk ? 'Please check your email address.' : 'Please add your name and a 10-digit phone number we can reach you at.'; err.hidden = false; return; }
      err.hidden = true;
      var b = form.querySelector('button[type=submit]'); b.disabled = true; b.textContent = 'Sending…';
      fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() })
        .then(function (r) {
          if (!r.ok) throw 0;
          qa('.f,.row,.chk,.note,button[type=submit]', form).forEach(function (el) { el.hidden = true; el.style.display = 'none'; });
          var s = form.querySelector('.sent'); s.hidden = false; s.focus();
        })
        .catch(function () { b.disabled = false; b.textContent = 'Request service →'; err.textContent = "That didn't send. Please try again or call " + PHONE + '.'; err.hidden = false; });
    });
  }

  // "What's wrong?" troubleshooter. u: 3 = call now, 2 = book soon, 1 = can usually wait
  var GAS = 'If you smell gas (rotten eggs), leave the building now. Don’t touch switches, then call your gas utility or 911 from outside.';
  var TS = {
    heat: { svc: 'Heating / furnace', items: [
      ['No heat at all', 3, ['Make sure the thermostat is set to HEAT and a few degrees above room temperature.', 'Replace thermostat batteries if the screen is blank.', 'Check that the furnace power switch (looks like a light switch) is ON and the breaker hasn’t tripped.', 'Make sure the furnace door panel is fully closed. Many furnaces won’t run with it open.'], 'In a Michigan winter, no heat can freeze pipes fast. Call us now.'],
      ['Blowing cold air', 2, ['Check the thermostat fan is set to AUTO, not ON.', 'Look at your air filter. A clogged filter can make a furnace overheat and shut the burners off.', 'Make sure the outdoor exhaust and intake pipes aren’t blocked by snow or ice.'], 'If it keeps happening, an ignitor, flame sensor or safety switch may need service.'],
      ['Short cycling (turns on and off)', 2, ['Replace a dirty air filter.', 'Make sure supply vents and return grilles aren’t blocked by furniture.', 'Check the thermostat isn’t near a heat source or in direct sun.'], 'Short cycling wears out parts and wastes energy. Book a diagnosis.'],
      ['Strange noises or smells', 2, ['A brief dusty smell at the first startup of the season is normal.', 'Banging, screeching or grinding are not normal. Turn the system off.', 'Burning-plastic or electrical smells: turn it off at the thermostat and switch.'], 'Noises usually mean a part is wearing out. Catching it early can save a bigger repair.', true],
      ['Carbon monoxide alarm sounding', 3, ['Get everyone outside to fresh air immediately.', 'Call 911 or your gas utility from outside.', 'Don’t go back in until responders say it’s safe.'], 'Once it’s safe, we’ll inspect your furnace and venting before it runs again.', true],
      ['Uneven heat / cold rooms', 1, ['Open all supply vents and check for blocked returns.', 'Replace the air filter.', 'Close blinds at night on large windows.'], 'Duct sealing, balancing or a ductless mini-split can fix rooms that never feel right.']
    ] },
    cool: { svc: 'Cooling / AC', items: [
      ['AC not turning on', 2, ['Set the thermostat to COOL and below room temperature.', 'Check the breaker for the outdoor unit and the furnace/air handler.', 'Check the outdoor disconnect box near the condenser is ON.', 'Replace thermostat batteries if the screen is blank.'], 'During a heat wave, especially with kids, seniors or pets at home, call us now.'],
      ['Blowing warm air', 2, ['Make sure the outdoor unit is running and its fan is spinning.', 'Clear leaves, grass and debris around the outdoor unit (2 ft of space).', 'Replace a dirty air filter.'], 'Warm air with the outdoor unit running can mean low refrigerant or a failed capacitor. Those need a certified technician.'],
      ['Ice on the lines or coil', 2, ['Turn the AC OFF and set the fan to ON to help thaw it.', 'Replace the air filter and open all vents.', 'Don’t chip at the ice.'], 'Freezing usually points to airflow or refrigerant problems. Book a visit once it thaws.'],
      ['Water leaking inside', 2, ['Turn the system off to limit water damage.', 'Check if the condensate pan is overflowing.', 'Check the condensate pump (if you have one) is plugged in.'], 'A clogged drain line is common and quick to fix. Book soon to protect ceilings and floors.'],
      ['Running constantly, house not cooling', 1, ['Replace the air filter.', 'Close blinds on sunny windows.', 'Hose off the outdoor coil gently (power off first).'], 'A tune-up often restores lost efficiency. If the system is older, ask us about repair vs. replace.']
    ] },
    plumb: { svc: 'Plumbing', items: [
      ['Burst pipe / active leak', 3, ['Shut off the main water valve (usually where the water line enters the basement).', 'Turn off power to any wet area if it is safe to do so.', 'Move valuables away and start soaking up water.'], 'Call us now. Fast action limits water damage.'],
      ['No hot water', 2, ['Gas heater: check the pilot light / status light on the unit.', 'Electric heater: check the breaker.', 'If you see water pooling around the tank, shut off its cold water supply.'], 'Most water heaters last around 8–12 years. We repair and install tank and tankless units.', true],
      ['Clogged or slow drain', 1, ['Try a plunger on a single slow drain.', 'Avoid chemical drain cleaners. They can damage pipes.'], 'If several drains are slow or gurgling, the main line may be blocked. Drain cleaning or hydro jetting clears it.'],
      ['Sewer backup', 3, ['Stop running water and flushing toilets right away.', 'Keep people and pets away from the backup.'], 'Sewage backups are a health hazard. Call us now for drain clearing and a camera inspection.'],
      ['Sump pump not working', 3, ['Check it’s plugged in and the GFCI outlet hasn’t tripped.', 'Make sure the float can move freely.'], 'With rain in the forecast or water rising, call now. A failed sump pump can flood a basement fast.'],
      ['Running toilet / dripping faucet', 1, ['Close the toilet’s shut-off valve behind it if it won’t stop running.', 'Check the flapper for wear.'], 'Small leaks waste a lot of water over time. Book a quick fix at your convenience.']
    ] },
    fridge: { svc: 'Commercial refrigeration', items: [
      ['Walk-in not holding temperature', 3, ['Make sure the door closes and seals fully, and the strip curtain is in place.', 'Check the evaporator fan is running and the coil isn’t a block of ice.', 'Move the most perishable product to a working unit if you can.'], 'Inventory is on the line. Call us now.'],
      ['Walk-in freezer warming up', 3, ['Keep the door closed as much as possible.', 'Check for ice build-up on the coil or door frame.', 'Check the breaker for the condensing unit.'], 'Call us now to protect frozen inventory.'],
      ['Ice machine not making ice', 2, ['Make sure the water supply valve is open.', 'Check that the unit has power and isn’t in a clean cycle.', 'Check the bin isn’t full (sensor may be stopping it).'], 'Scale build-up and failed sensors are common. Book a service visit.'],
      ['Unit is loud or keeps cycling', 2, ['Clear boxes and debris away from the condenser.', 'Check the condenser coil isn’t clogged with dust.'], 'Noise and cycling often come before a breakdown. Book before it fails.']
    ] }
  };
  var list = $('ts-list'), out = $('ts-out'), sys = 'heat';
  function urgLabel(u) { return u === 3 ? 'Urgent: call now' : u === 2 ? 'Book soon' : 'Can usually wait'; }
  function renderOut(i) {
    var it = TS[sys].items[i], u = it[1];
    qa('button', list).forEach(function (b, j) { b.setAttribute('aria-pressed', j === i); });
    var gas = sys === 'heat' || /hot water/.test(it[0]) ? '<p class="warn"><b>Safety first.</b> ' + GAS + '</p>' : '';
    out.innerHTML = '<span class="urg u' + u + '">' + urgLabel(u) + '</span><h3>' + it[0] + '</h3>' + gas +
      '<p><b>Safe things to check first:</b></p><ol>' + it[2].map(function (s) { return '<li>' + s + '</li>'; }).join('') + '</ol>' +
      '<p>' + it[3] + '</p><div class="ts-acts">' +
      (u === 3 ? '<a class="btn btn-red" href="' + TEL + '">Call ' + PHONE + '</a><a class="btn btn-navy" href="#book" data-ts="1">Request service</a>'
               : '<a class="btn btn-red" href="#book" data-ts="1">Book this repair</a><a class="btn btn-navy" href="' + TEL + '">Call ' + PHONE + '</a>') + '</div>';
    out.querySelector('[data-ts]').addEventListener('click', function () { prefill(TS[sys].svc, it[0] + '. (From the online troubleshooter.)', u === 3); });
  }
  function renderList() {
    list.innerHTML = '';
    TS[sys].items.forEach(function (it, i) { var b = document.createElement('button'); b.type = 'button'; b.textContent = it[0]; b.setAttribute('aria-pressed', 'false'); b.addEventListener('click', function () { renderOut(i); if (window.innerWidth < 900) out.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }); list.appendChild(b); });
    out.innerHTML = '<div class="ts-empty"><p>Pick what’s happening to see safe checks, how urgent it is, and the fastest way to get help.</p></div>';
  }
  if (list) {
    var start = { cooling: 'cool', plumbing: 'plumb', refrigeration: 'fridge' }[document.documentElement.dataset.page];
    if (start) sys = start;
    qa('.ts-sys button').forEach(function (b) {
      b.setAttribute('aria-pressed', b.dataset.sys === sys);
      b.addEventListener('click', function () { sys = b.dataset.sys; qa('.ts-sys button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); renderList(); });
    });
    renderList();
    if (document.documentElement.dataset.page === 'emergency') renderOut(0);
  }

  // Repair vs. replace calculator (rule of thumb: age x repair cost > $5,000)
  var cs = $('c-sys'), ca = $('c-age'), cc = $('c-cost');
  function calc() {
    var age = +ca.value, cost = +cc.value, life = +cs.options[cs.selectedIndex].dataset.life, score = age * cost;
    $('c-age-v').textContent = age + (age === 1 ? ' year' : ' years');
    $('c-cost-v').textContent = '$' + cost.toLocaleString();
    var pct = Math.min(100, score / 10000 * 100), end = age >= life;
    $('c-needle').style.left = Math.max(2, Math.min(98, pct)) + '%';
    var v = score > 5000 || (end && cost > 500) ? ['Consider replacing', 'Age × repair cost is $' + score.toLocaleString() + (end ? ', and the system is at or past its typical ' + life + '-year lifespan.' : '.') + ' A new high-efficiency system may save more over time.']
          : score > 3500 ? ['It’s a close call', 'Age × repair cost is $' + score.toLocaleString() + '. Repair is reasonable, but get honest advice on what’s coming next.']
          : ['Repair likely makes sense', 'Age × repair cost is $' + score.toLocaleString() + ', under the $5,000 rule of thumb.'];
    $('c-out').innerHTML = '<b>' + v[0] + '</b>' + v[1] + ' <span class="small">Estimate only. A technician will confirm.</span>';
  }
  if (cs) { [cs, ca, cc].forEach(function (el) { el.addEventListener('input', calc); }); calc(); }

  // Service-area finder
  var finder = $('finder');
  if (finder) {
    var cities = qa('.cities li'), counties = ['livingston', 'macomb', 'monroe', 'oakland', 'washtenaw', 'wayne'];
    var norm = function (s) { return s.toLowerCase().replace(/\b(charter|twp|township|city|of|mi|michigan)\b\.?/g, '').replace(/[^a-z]/g, ''); };
    finder.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = $('city-in').value.trim(), o = $('finder-out'), n = norm(v), hit = null;
      cities.forEach(function (li) { li.classList.remove('hit'); if (n && norm(li.textContent) === n) hit = li; });
      if (!n) { o.textContent = 'Type your city to check.'; o.className = 'finder-out'; return; }
      if (hit) { hit.classList.add('hit'); o.innerHTML = '✓ Yes! We serve <b>' + hit.textContent + '</b>. <a href="#book">Book service</a> or call <a href="' + TEL + '">' + PHONE + '</a>.'; o.className = 'finder-out yes'; }
      else if (counties.some(function (c) { return n.indexOf(c) > -1; })) { o.innerHTML = '✓ Yes, we serve ' + v + ' County. <a href="#book">Book service</a>.'; o.className = 'finder-out yes'; }
      else { o.innerHTML = 'We serve many communities across Southeast Michigan beyond this list. Call <a href="' + TEL + '">' + PHONE + '</a> and we’ll confirm.'; o.className = 'finder-out maybe'; }
    });
  }
})();
