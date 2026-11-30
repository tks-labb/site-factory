// TruVision AI chat widget: talks to /api/chat (Netlify Function).
(function () {
  var history = [], busy = false;
  var root = document.createElement('div'); root.className = 'tc-chat';
  root.innerHTML =
    '<button class="tc-open" type="button" aria-expanded="false" aria-controls="tc-panel"><span class="rec"><b></b></span><span class="lbl">Ask AI</span><span class="sr">Open chat</span></button>' +
    '<section class="tc-panel" id="tc-panel" role="dialog" aria-label="Chat with TruVision Marketing" hidden>' +
      '<header class="tc-head"><div><b>TruVision assistant</b><small>AI-powered · may make mistakes</small></div><button class="tc-x" type="button" aria-label="Close chat">✕</button></header>' +
      '<div class="tc-log" aria-live="polite"></div><div class="tc-chips"></div>' +
      '<form class="tc-form"><label class="sr" for="tc-in">Message</label><input id="tc-in" autocomplete="off" maxlength="1500" placeholder="Ask about video, drone, social…"><button type="submit" aria-label="Send">↑</button></form>' +
    '</section>';
  document.body.appendChild(root);
  var openBtn = root.querySelector('.tc-open'), panel = root.querySelector('.tc-panel'), log = root.querySelector('.tc-log'),
      form = root.querySelector('.tc-form'), input = root.querySelector('#tc-in'), chips = root.querySelector('.tc-chips'), send = form.querySelector('button');
  function add(role, text) {
    var m = document.createElement('div'); m.className = 'tc-msg ' + role;
    text.split(/(#book)/).forEach(function (part) {
      if (part === '#book') { var a = document.createElement('a'); a.href = '#book'; a.textContent = 'the booking form'; a.addEventListener('click', function () { close(); }); m.appendChild(a); }
      else m.appendChild(document.createTextNode(part));
    });
    log.appendChild(m); log.scrollTop = log.scrollHeight;
  }
  function typing(on) { var t = log.querySelector('.wait'); if (on && !t) { t = document.createElement('div'); t.className = 'tc-msg bot wait'; t.textContent = '…'; log.appendChild(t); } if (!on && t) t.remove(); }
  function ask(text) {
    text = text.trim(); if (!text || busy) return;
    chips.hidden = true; add('me', text); history.push({ role: 'user', content: text }); busy = true; send.disabled = true; typing(true);
    fetch('/api/chat', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ messages: history }) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) { typing(false); if (res.ok && res.j.reply) { add('bot', res.j.reply); history.push({ role: 'assistant', content: res.j.reply }); } else { history.pop(); add('bot', 'Sorry, the chat is unavailable right now. Use #book and we\'ll get back to you.'); } })
      .catch(function () { typing(false); history.pop(); add('bot', 'I couldn\'t connect. Use #book and we\'ll get back to you.'); })
      .then(function () { busy = false; send.disabled = false; input.focus(); });
  }
  function open() { panel.hidden = false; openBtn.setAttribute('aria-expanded', 'true'); if (!log.children.length) start(); setTimeout(function () { input.focus(); }, 50); }
  function close() { panel.hidden = true; openBtn.setAttribute('aria-expanded', 'false'); }
  function start() {
    add('bot', "Hi! I can help with video, drone, real estate photos, social media and ads. What are you looking to create?");
    ['Do you do drone for listings?', 'Can you run our Instagram?', 'Restaurant content shoot', 'How do I get a quote?'].forEach(function (q) { var b = document.createElement('button'); b.type = 'button'; b.textContent = q; b.addEventListener('click', function () { ask(q); }); chips.appendChild(b); });
  }
  openBtn.addEventListener('click', function () { panel.hidden ? open() : close(); });
  root.querySelector('.tc-x').addEventListener('click', close);
  panel.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  form.addEventListener('submit', function (e) { e.preventDefault(); var v = input.value; input.value = ''; ask(v); });
})();
