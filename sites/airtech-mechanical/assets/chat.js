// Airtech Mechanical AI assistant: talks to /api/chat (Netlify Function).
(function () {
  var history = [], busy = false;
  var root = document.createElement('div'); root.className = 'ac-chat';
  root.innerHTML =
    '<button class="ac-open" type="button" aria-expanded="false" aria-controls="ac-panel"><span class="dot"><svg viewBox="0 0 24 24"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg></span><span class="lbl">Ask a question</span></button>' +
    '<section class="ac-panel" id="ac-panel" role="dialog" aria-label="Chat with Airtech Mechanical" hidden>' +
      '<header class="ac-head"><div><b>Airtech assistant</b><small>AI-powered · for emergencies call (734) 560-0582</small></div><button class="ac-x" type="button" aria-label="Close chat">✕</button></header>' +
      '<div class="ac-log" aria-live="polite"></div><div class="ac-chips"></div>' +
      '<form class="ac-form"><label class="sr" for="ac-in">Message</label><input id="ac-in" autocomplete="off" maxlength="1500" placeholder="Describe the problem…"><button type="submit" aria-label="Send">↑</button></form>' +
    '</section>';
  document.body.appendChild(root);
  var openBtn = root.querySelector('.ac-open'), panel = root.querySelector('.ac-panel'), log = root.querySelector('.ac-log'),
      form = root.querySelector('.ac-form'), input = root.querySelector('#ac-in'), chips = root.querySelector('.ac-chips'), send = form.querySelector('button');
  function add(role, text) {
    var m = document.createElement('div'); m.className = 'ac-msg ' + role;
    text.split(/(#book|\(734\) 560-0582)/).forEach(function (part) {
      if (part === '#book') { var a = document.createElement('a'); a.href = '#book'; a.textContent = 'the booking form'; a.addEventListener('click', close); m.appendChild(a); }
      else if (part === '(734) 560-0582') { var t = document.createElement('a'); t.href = 'tel:+17345600582'; t.textContent = part; m.appendChild(t); }
      else m.appendChild(document.createTextNode(part));
    });
    log.appendChild(m); log.scrollTop = log.scrollHeight;
  }
  function typing(on) { var t = log.querySelector('.wait'); if (on && !t) { t = document.createElement('div'); t.className = 'ac-msg bot wait'; t.textContent = '…'; log.appendChild(t); } if (!on && t) t.remove(); }
  function ask(text) {
    text = text.trim(); if (!text || busy) return;
    chips.hidden = true; add('me', text); history.push({ role: 'user', content: text }); busy = true; send.disabled = true; typing(true);
    fetch('/api/chat', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ messages: history }) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) { typing(false); if (res.ok && res.j.reply) { add('bot', res.j.reply); history.push({ role: 'assistant', content: res.j.reply }); } else { history.pop(); add('bot', 'Sorry, chat is unavailable right now. Call (734) 560-0582 or use #book.'); } })
      .catch(function () { typing(false); history.pop(); add('bot', 'I couldn\'t connect. Call (734) 560-0582 or use #book.'); })
      .then(function () { busy = false; send.disabled = false; input.focus(); });
  }
  function open() { panel.hidden = false; openBtn.setAttribute('aria-expanded', 'true'); if (!log.children.length) start(); setTimeout(function () { input.focus(); }, 50); }
  function close() { panel.hidden = true; openBtn.setAttribute('aria-expanded', 'false'); }
  function start() {
    add('bot', "Hi! I'm the Airtech Mechanical assistant. Tell me what's going on with your heating, cooling or plumbing and I'll help you figure out next steps.");
    ['My furnace is blowing cold air', 'AC is running but not cooling', 'Do you service my city?', 'Do you offer financing?'].forEach(function (q) { var b = document.createElement('button'); b.type = 'button'; b.textContent = q; b.addEventListener('click', function () { ask(q); }); chips.appendChild(b); });
  }
  openBtn.addEventListener('click', function () { panel.hidden ? open() : close(); });
  root.querySelector('.ac-x').addEventListener('click', close);
  panel.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  form.addEventListener('submit', function (e) { e.preventDefault(); var v = input.value; input.value = ''; ask(v); });
})();
