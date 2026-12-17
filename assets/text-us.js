/* On a phone "Text" opens the Messages app (iMessage / SMS) to our number; on a computer "Chat with us" opens a live chat.
   Both land in the Proliance CRM (Website Texts) where the call center answers. */
(function () {
  var NUMBER = '3802208093', PRETTY = '(380) 220-8093', BRAND = 'Columbus Appliance Repair';
  var API = 'https://www.hub-proliance.com/api/public/site-chat';
  var ua = navigator.userAgent || '';
  var ios = /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  var phone = ios || /Android|Mobile/i.test(ua);
  var smsHref = 'sms:+1' + NUMBER + (ios ? '&' : '?') + 'body=' + encodeURIComponent('Hi! I need appliance repair: ');
  function track(kind) { try { if (typeof gtag === 'function') gtag('event', 'text_us', { method: kind }); } catch (e) {} }
  // call center hours (7 AM–7 PM Eastern) — used until the live status arrives
  function inHours() {
    try { var h = Number(new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', hour: 'numeric', hour12: false }).format(new Date())) % 24; return h >= 7 && h < 19; } catch (e) { return true; }
  }

  var F = 'Inter,system-ui,-apple-system,Segoe UI,sans-serif';
  var css = document.createElement('style');
  css.textContent = [
    '@keyframes tuPulse{0%{box-shadow:0 0 0 0 rgba(34,197,94,.75)}70%{box-shadow:0 0 0 9px rgba(34,197,94,0)}100%{box-shadow:0 0 0 0 rgba(34,197,94,0)}}',
    '@keyframes tuRing{0%{transform:scale(1);opacity:.5}100%{transform:scale(1.55);opacity:0}}',
    '@keyframes tuUp{from{opacity:0;transform:translateY(14px) scale(.98)}to{opacity:1;transform:none}}',
    '@keyframes tuDots{0%,80%,100%{opacity:.25}40%{opacity:1}}',
    '.tu-dot{display:inline-block;width:9px;height:9px;border-radius:50%;background:#22c55e;animation:tuPulse 1.6s infinite;flex:none}',
    '.tu-dot.off{background:#9ca3af;animation:none}',
    '.mobile-bar .mb-text{background:#16a34a;color:#fff;position:relative}',
    '.mobile-bar .mb-text .tu-dot{position:absolute;top:7px;right:9px;width:8px;height:8px;background:#bbf7d0}',
    '.tu-launch{position:fixed;right:22px;bottom:22px;z-index:70;display:flex;align-items:center;gap:12px;background:#fff;color:#111827;border:0;border-radius:999px;padding:8px 22px 8px 8px;font-family:' + F + ';box-shadow:0 12px 32px rgba(15,23,42,.28);cursor:pointer;transition:transform .2s;text-decoration:none}',
    '.tu-launch:hover{transform:translateY(-2px)}',
    '.tu-av{position:relative;width:48px;height:48px;border-radius:50%;background:linear-gradient(135deg,#22c55e,#15803d);display:flex;align-items:center;justify-content:center;font-size:22px;color:#fff;flex:none;isolation:isolate}',
    '.tu-launch .tu-av::before{content:"";position:absolute;inset:0;border-radius:50%;background:#22c55e;animation:tuRing 1.8s ease-out infinite;z-index:-1}',
    '.tu-av .tu-dot{position:absolute;right:0;bottom:1px;border:2px solid #fff;width:13px;height:13px}',
    '.tu-lt{display:flex;flex-direction:column;align-items:flex-start;line-height:1.2}',
    '.tu-lt b{font-size:16px;font-weight:800}.tu-lt span{font-size:12.5px;color:#16a34a;font-weight:600;margin-top:3px}',
    '.tu-lt span.off{color:#6b7280}',
    '.tu-badge{position:absolute;top:2px;left:40px;background:#dc2626;color:#fff;border-radius:999px;font-size:11px;font-weight:700;padding:2px 7px;display:none}',
    '.tu-teaser{position:fixed;right:22px;bottom:98px;z-index:70;max-width:280px;background:#fff;border-radius:18px 18px 4px 18px;padding:14px 36px 14px 16px;font:14px/1.45 ' + F + ';color:#1f2937;box-shadow:0 12px 32px rgba(15,23,42,.22);animation:tuUp .35s ease;cursor:pointer}',
    '.tu-teaser b{color:#111827}.tu-teaser .tu-tx{position:absolute;right:8px;top:6px;background:none;border:0;font-size:17px;color:#9ca3af;cursor:pointer}',
    '.tu-panel{position:fixed;right:22px;bottom:98px;z-index:71;width:370px;max-width:calc(100vw - 44px);height:540px;max-height:calc(100vh - 124px);background:#fff;border-radius:20px;box-shadow:0 24px 70px rgba(15,23,42,.35);font-family:' + F + ';color:#1f2937;display:none;flex-direction:column;overflow:hidden}',
    '.tu-panel.open{display:flex;animation:tuUp .25s ease}',
    '.tu-head{background:linear-gradient(135deg,#0f2a4f,#1a3c6e 55%,#15803d);color:#fff;padding:16px 48px 16px 16px;display:flex;align-items:center;gap:12px;position:relative}',
    '.tu-head .tu-av{width:46px;height:46px;font-size:21px;background:rgba(255,255,255,.16)}.tu-head .tu-av .tu-dot{border-color:#1a3c6e}',
    '.tu-head b{display:block;font-size:16px}.tu-st{font-size:12.5px;opacity:.95;margin-top:3px}',
    '.tu-x{position:absolute;right:12px;top:12px;width:30px;height:30px;border-radius:50%;background:rgba(255,255,255,.15);border:0;color:#fff;font-size:15px;line-height:30px;cursor:pointer}',
    '.tu-log{flex:1;overflow-y:auto;padding:16px 14px;background:#f5f7fb;display:flex;flex-direction:column;gap:10px}',
    '.tu-m{max-width:80%;padding:10px 13px;border-radius:16px;font-size:14px;line-height:1.45;word-wrap:break-word;box-shadow:0 1px 2px rgba(0,0,0,.06)}',
    '.tu-m small{display:block;font-size:11px;font-weight:700;color:#15803d;margin-bottom:2px}',
    '.tu-in{align-self:flex-start;background:#fff;border-bottom-left-radius:5px}',
    '.tu-out{align-self:flex-end;background:linear-gradient(135deg,#16a34a,#15803d);color:#fff;border-bottom-right-radius:5px}',
    '.tu-note{align-self:center;font-size:12px;color:#6b7280;text-align:center}',
    '.tu-typing{align-self:flex-start;background:#fff;border-radius:16px;padding:11px 14px;display:none}.tu-typing i{display:inline-block;width:6px;height:6px;margin:0 2px;border-radius:50%;background:#9ca3af;animation:tuDots 1.2s infinite}.tu-typing i:nth-child(2){animation-delay:.2s}.tu-typing i:nth-child(3){animation-delay:.4s}',
    '.tu-form{padding:12px 14px 12px;border-top:1px solid #eef0f4;display:flex;flex-direction:column;gap:8px;background:#fff}',
    '.tu-form input,.tu-form textarea{width:100%;box-sizing:border-box;border:1px solid #e1e5ec;border-radius:12px;padding:10px 12px;font:14px ' + F + ';outline:none;background:#fff}',
    '.tu-form input:focus,.tu-form textarea:focus{border-color:#16a34a;box-shadow:0 0 0 3px rgba(22,163,74,.15)}',
    '.tu-who{display:grid;grid-template-columns:1fr 1fr;gap:8px}.tu-who label{grid-column:1/-1}',
    '.tu-c{display:flex;gap:7px;font-size:11px;color:#6b7280;line-height:1.4}',
    '.tu-row{display:flex;gap:8px;align-items:flex-end}.tu-row textarea{min-height:46px;max-height:110px;flex:1;resize:none}',
    '.tu-send{width:46px;height:46px;border-radius:50%;border:0;background:#16a34a;color:#fff;font-size:18px;cursor:pointer;flex:none;transition:background .15s}.tu-send:hover{background:#15803d}',
    '.tu-msg{font-size:12.5px;color:#b91c1c}.tu-msg:empty{display:none}',
    '.tu-foot{font-size:11px;color:#9ca3af;text-align:center}.tu-foot a{color:#6b7280;font-weight:600;text-decoration:none}'
  ].join('');
  document.head.appendChild(css);

  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function ready(fn) { if (document.readyState !== 'loading') fn(); else document.addEventListener('DOMContentLoaded', fn); }
  ready(function () {
    if (phone) {
      var bar = document.querySelector('.mobile-bar');
      if (bar) {
        var a = document.createElement('a');
        a.className = 'mb-text'; a.href = smsHref; a.innerHTML = '💬 Text<span class="tu-dot"></span>';
        a.addEventListener('click', function () { track('sms'); });
        var call = bar.querySelector('.mb-call');
        if (call && call.nextSibling) bar.insertBefore(a, call.nextSibling); else bar.appendChild(a);
        return;
      }
      var b = document.createElement('a');
      b.className = 'tu-launch'; b.href = smsHref; b.style.bottom = '84px';
      b.innerHTML = '<span class="tu-av">💬<span class="tu-dot"></span></span><span class="tu-lt"><b>Text us</b><span>We reply in minutes</span></span>';
      b.addEventListener('click', function () { track('sms'); });
      document.body.appendChild(b);
      return;
    }

    // ---- computer: live chat ----
    var sid; try { sid = localStorage.getItem('tu_sid'); } catch (e) {}
    if (!sid || !/^[a-z0-9]{16,40}$/.test(sid)) { sid = ''; for (var i = 0; i < 24; i++) sid += 'abcdefghijklmnopqrstuvwxyz0123456789'[Math.floor(Math.random() * 36)]; try { localStorage.setItem('tu_sid', sid); } catch (e) {} }
    var started = false; try { started = localStorage.getItem('tu_started') === '1'; } catch (e) {}
    var last = '1970-01-01T00:00:00.000Z', seen = {}, timer = null, idleSince = Date.now(), unseen = 0, waiting = false;
    var status = { online: inHours(), agent: null };

    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'tu-launch'; btn.setAttribute('aria-label', 'Chat with us');
    btn.innerHTML = '<span class="tu-av">💬<span class="tu-dot"></span></span><span class="tu-badge"></span><span class="tu-lt"><b>Chat with us</b><span class="tu-ls"></span></span>';
    var panel = document.createElement('div');
    panel.className = 'tu-panel'; panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', 'Chat with us');
    panel.innerHTML =
      '<div class="tu-head"><span class="tu-av">🛠️<span class="tu-dot"></span></span><div><b>' + BRAND + '</b><div class="tu-st"></div></div>' +
      '<button type="button" class="tu-x" aria-label="Close">✕</button></div>' +
      '<div class="tu-log"><div class="tu-m tu-in tu-hi"></div><div class="tu-typing"><i></i><i></i><i></i></div></div>' +
      '<form class="tu-form" novalidate>' +
      '<div class="tu-who"><input name="name" placeholder="Your name" autocomplete="name" maxlength="80">' +
      '<input name="phone" type="tel" placeholder="Mobile (optional)" autocomplete="tel" maxlength="20">' +
      '<label class="tu-c"><input type="checkbox" name="consent" style="width:auto;margin-top:2px"> If I leave the page, ' + BRAND +
      ' may text me the reply. Msg &amp; data rates may apply. Reply STOP to opt out.</label></div>' +
      '<input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;width:1px;height:1px" aria-hidden="true">' +
      '<div class="tu-row"><textarea name="message" rows="1" placeholder="Type your message…" maxlength="1500"></textarea><button type="submit" class="tu-send" aria-label="Send">➤</button></div>' +
      '<div class="tu-msg" aria-live="polite"></div>' +
      '<div class="tu-foot">Prefer to talk? Call <a href="tel:+1' + NUMBER + '">' + PRETTY + '</a></div></form>';
    document.body.appendChild(panel); document.body.appendChild(btn);
    var log = panel.querySelector('.tu-log'), form = panel.querySelector('form'), msg = panel.querySelector('.tu-msg'), who = panel.querySelector('.tu-who'),
      badge = btn.querySelector('.tu-badge'), typing = panel.querySelector('.tu-typing');
    if (started) who.style.display = 'none';

    function paintStatus() {
      var on = status.online, name = status.agent;
      [].forEach.call(document.querySelectorAll('.tu-launch .tu-dot,.tu-head .tu-dot'), function (d) { d.classList.toggle('off', !on); });
      var ls = btn.querySelector('.tu-ls');
      ls.textContent = on ? (name ? name + ' is online now' : 'Agent is online now') : 'Leave us a message';
      ls.classList.toggle('off', !on);
      panel.querySelector('.tu-st').textContent = on ? '● ' + (name ? name + ' is active now' : 'Agent is active now') + ' · replies in ~1 min' : 'We\'re away now · we reply from 7 AM';
      panel.querySelector('.tu-hi').innerHTML = on
        ? 'Hi there! 👋 ' + (name ? 'I\'m <b>' + esc(name) + '</b>. ' : '') + 'How can we help? Tell us which appliance and what\'s going on.'
        : 'Hi! 👋 Our team is away right now. Leave a message (and your mobile number) and we\'ll get back to you first thing in the morning.';
    }
    function add(m) {
      if (seen[m.id]) return; seen[m.id] = 1;
      if (m.incoming && m.id.indexOf('tmp') !== 0) {
        var tmps = log.querySelectorAll('.tu-tmp');
        for (var k = 0; k < tmps.length; k++) if (tmps[k].getAttribute('data-b') === m.body) { tmps[k].classList.remove('tu-tmp'); tmps[k].removeAttribute('data-b'); if (m.at > last) last = m.at; return; }
      }
      var d = document.createElement('div');
      d.className = 'tu-m ' + (m.incoming ? 'tu-out' : 'tu-in') + (m.id.indexOf('tmp') === 0 ? ' tu-tmp' : '');
      if (m.id.indexOf('tmp') === 0) d.setAttribute('data-b', m.body);
      d.innerHTML = (m.by ? '<small>' + esc(m.by) + '</small>' : '') + esc(m.body).replace(/\n/g, '<br>');
      log.insertBefore(d, typing);
      if (!m.incoming) { waiting = false; typing.style.display = 'none'; }
      log.scrollTop = log.scrollHeight;
      if (m.id.indexOf('tmp') !== 0 && m.at > last) last = m.at;
      if (!m.incoming && !panel.classList.contains('open')) { unseen++; badge.textContent = unseen; badge.style.display = 'block'; }
    }
    function poll() {
      if (document.visibilityState !== 'visible') return;
      fetch(API + '?sid=' + (started ? sid : '') + '&after=' + encodeURIComponent(last), { headers: { Accept: 'application/json' } })
        .then(function (r) { return r.json(); })
        .then(function (j) { if (j.status) { status = j.status; paintStatus(); } (j.messages || []).forEach(add); }).catch(function () {});
    }
    function schedule() {
      clearTimeout(timer);
      if (!started || Date.now() - idleSince > 20 * 60e3) return; // stop after 20 idle minutes
      timer = setTimeout(function () { poll(); schedule(); }, panel.classList.contains('open') ? 4000 : 30000);
    }
    paintStatus(); poll(); schedule();

    // a greeting bubble after a few seconds (once per visit, only when an agent is on shift)
    var teased = false; try { teased = sessionStorage.getItem('tu_teased') === '1'; } catch (e) {}
    if (!teased && !started) setTimeout(function () {
      if (panel.classList.contains('open') || !status.online) return;
      var t = document.createElement('div');
      t.className = 'tu-teaser';
      t.innerHTML = '<button type="button" class="tu-tx" aria-label="Close">×</button>👋 Hi! ' + (status.agent ? '<b>' + esc(status.agent) + '</b> is online.' : 'An agent is online.') + ' Need help with an appliance? Chat with us now.';
      document.body.appendChild(t);
      try { sessionStorage.setItem('tu_teased', '1'); } catch (e) {}
      t.addEventListener('click', function (e) { t.remove(); if (!e.target.classList.contains('tu-tx')) openPanel(); });
      setTimeout(function () { if (t.parentNode) t.remove(); }, 15000);
    }, 6000);

    function openPanel() {
      panel.classList.add('open'); idleSince = Date.now(); unseen = 0; badge.style.display = 'none';
      var tz = document.querySelector('.tu-teaser'); if (tz) tz.remove();
      track('chat_open'); form.elements.message.focus(); if (started) poll(); schedule();
    }
    btn.addEventListener('click', function () { if (panel.classList.contains('open')) { panel.classList.remove('open'); schedule(); } else openPanel(); });
    panel.querySelector('.tu-x').addEventListener('click', function () { panel.classList.remove('open'); schedule(); });
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') { poll(); schedule(); } });
    form.elements.message.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); form.requestSubmit ? form.requestSubmit() : form.dispatchEvent(new Event('submit')); } });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = form.elements, text = (f.message.value || '').trim();
      msg.textContent = '';
      if (!text) return;
      var digits = (f.phone.value || '').replace(/\D/g, '');
      if (!started && digits && digits.length < 10) { msg.textContent = 'Please check the phone number (or leave it empty).'; return; }
      var payload = { sid: sid, message: text, website: f.website.value };
      if (!started) { payload.name = f.name.value; payload.phone = f.phone.value; payload.consent = f.consent.checked; }
      add({ id: 'tmp' + Date.now(), incoming: true, body: text, at: last });
      f.message.value = ''; idleSince = Date.now();
      fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(payload) })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (x) {
          if (!x.ok) { msg.textContent = (x.j && x.j.error) || 'Could not send — please call ' + PRETTY + '.'; return; }
          if (!started) {
            started = true; try { localStorage.setItem('tu_started', '1'); } catch (e) {}
            who.style.display = 'none'; track('chat_sent');
            var d = document.createElement('div'); d.className = 'tu-note';
            d.textContent = status.online ? 'Message sent ✓ ' + (status.agent || 'An agent') + ' will reply here in a moment.' : 'Message sent ✓ We\'ll reply as soon as we\'re back.';
            log.insertBefore(d, typing);
          }
          if (status.online) { waiting = true; setTimeout(function () { if (waiting) { typing.style.display = 'block'; log.scrollTop = log.scrollHeight; } }, 2500); }
          schedule();
        })
        .catch(function () { msg.textContent = 'Could not send — please call ' + PRETTY + '.'; });
    });
  });
})();

/* Company holidays (Proliance CRM → Dashboard → Holidays): "We're closed …" bar before / on a holiday, and closed days refused in the booking date field. */
(function () { if (document.querySelector('script[data-pl-holidays]')) return; var s = document.createElement('script'); s.src = 'https://www.hub-proliance.com/holiday-banner.js'; s.defer = true; s.setAttribute('data-pl-holidays', '1'); document.head.appendChild(s); })();
(function () { if (document.querySelector('script[data-pl-track]')) return; var s = document.createElement('script'); s.src = 'https://www.hub-proliance.com/site-track.js'; s.defer = true; s.setAttribute('data-pl-track', '1'); document.head.appendChild(s); })();
