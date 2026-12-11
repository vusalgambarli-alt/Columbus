/* On a phone "Text" opens the Messages app (iMessage / SMS) to our number; on a computer "Chat with us" opens a live chat.
   Both land in the Proliance CRM (Website Texts) where the call center answers. */
(function () {
  var NUMBER = '3802208093', PRETTY = '(380) 220-8093', BRAND = 'Columbus Appliance Repair';
  var ua = navigator.userAgent || '';
  var ios = /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  var phone = ios || /Android|Mobile/i.test(ua);
  var body = encodeURIComponent('Hi! I need appliance repair: ');
  var smsHref = 'sms:+1' + NUMBER + (ios ? '&' : '?') + 'body=' + body;
  function track(kind) { try { if (typeof gtag === 'function') gtag('event', 'text_us', { method: kind }); } catch (e) {} }

  var css = document.createElement('style');
  css.textContent =
    '.tu-btn{position:fixed;right:20px;bottom:20px;z-index:70;display:flex;align-items:center;gap:8px;background:#16a34a;color:#fff;border:0;border-radius:999px;padding:13px 20px;font:700 15px/1 Inter,system-ui,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.25);cursor:pointer;text-decoration:none}' +
    '.tu-btn:hover{background:#15803d}' +
    '.mobile-bar .mb-text{background:#16a34a;color:#fff}' +
    '.tu-panel{position:fixed;right:20px;bottom:84px;z-index:71;width:340px;max-width:calc(100vw - 40px);background:#fff;border-radius:14px;box-shadow:0 20px 60px rgba(0,0,0,.3);font-family:Inter,system-ui,sans-serif;color:#1f2937;display:none;overflow:hidden}' +
    '.tu-panel.open{display:block}' +
    '.tu-head{background:#1a3c6e;color:#fff;padding:14px 16px}.tu-head b{display:block;font-size:16px}.tu-head span{font-size:12.5px;opacity:.85}' +
    '.tu-x{position:absolute;right:10px;top:8px;background:none;border:0;color:#fff;font-size:22px;cursor:pointer}' +
    '.tu-form{padding:14px 16px;display:flex;flex-direction:column;gap:9px}' +
    '.tu-form input,.tu-form textarea{width:100%;box-sizing:border-box;border:1px solid #d1d5db;border-radius:8px;padding:10px 11px;font:14px Inter,system-ui,sans-serif}' +
    '.tu-form textarea{min-height:44px;resize:none}' +
    '.tu-form label.tu-c{display:flex;gap:7px;font-size:11.5px;color:#6b7280;line-height:1.45}' +
    '.tu-form button{background:#16a34a;color:#fff;border:0;border-radius:8px;padding:12px;font:700 15px Inter,system-ui,sans-serif;cursor:pointer}' +
    '.tu-form button[disabled]{opacity:.6}' +
    '.tu-msg{font-size:13px;color:#b91c1c}' +
    '.tu-log{height:300px;overflow-y:auto;padding:12px 14px;background:#f3f4f6;display:flex;flex-direction:column;gap:8px}' +
    '.tu-m{max-width:82%;padding:9px 12px;border-radius:14px;font-size:14px;line-height:1.45;word-wrap:break-word}' +
    '.tu-m small{display:block;font-size:11px;font-weight:700;color:#1a3c6e;margin-bottom:2px}' +
    '.tu-in{align-self:flex-start;background:#fff;border:1px solid #e5e7eb;border-bottom-left-radius:4px}' +
    '.tu-out{align-self:flex-end;background:#16a34a;color:#fff;border-bottom-right-radius:4px}' +
    '.tu-note{align-self:center;font-size:12px;color:#6b7280}' +
    '.tu-who{display:flex;flex-direction:column;gap:8px}' +
    '.tu-row{display:flex;gap:8px;align-items:flex-end}.tu-row textarea{min-height:44px;flex:1}.tu-row button{width:46px;height:44px;padding:0;font-size:18px}' +
    '.tu-badge{background:#dc2626;color:#fff;border-radius:999px;font-size:11px;padding:2px 7px;margin-left:4px}';
  document.head.appendChild(css);

  function ready(fn) { if (document.readyState !== 'loading') fn(); else document.addEventListener('DOMContentLoaded', fn); }
  ready(function () {
    if (phone) {
      var bar = document.querySelector('.mobile-bar');
      if (bar) {
        var a = document.createElement('a');
        a.className = 'mb-text'; a.href = smsHref; a.textContent = '💬 Text';
        a.addEventListener('click', function () { track('sms'); });
        var call = bar.querySelector('.mb-call');
        if (call && call.nextSibling) bar.insertBefore(a, call.nextSibling); else bar.appendChild(a);
        return;
      }
      var b = document.createElement('a');
      b.className = 'tu-btn'; b.href = smsHref; b.textContent = '💬 Text us';
      b.style.bottom = '84px';
      b.addEventListener('click', function () { track('sms'); });
      document.body.appendChild(b);
      return;
    }
    // computer: live chat window (messages go to the Proliance CRM; the call center answers here in real time)
    var API = 'https://www.hub-proliance.com/api/public/site-chat';
    var sid; try { sid = localStorage.getItem('tu_sid'); } catch (e) {}
    if (!sid || !/^[a-z0-9]{16,40}$/.test(sid)) { sid = ''; for (var i = 0; i < 24; i++) sid += 'abcdefghijklmnopqrstuvwxyz0123456789'[Math.floor(Math.random() * 36)]; try { localStorage.setItem('tu_sid', sid); } catch (e) {} }
    var started = false; try { started = localStorage.getItem('tu_started') === '1'; } catch (e) {}
    var last = '1970-01-01T00:00:00.000Z', seen = {}, timer = null, idleSince = Date.now(), unseen = 0;
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'tu-btn'; btn.innerHTML = '💬 Chat with us<span class="tu-badge" style="display:none"></span>';
    var panel = document.createElement('div');
    panel.className = 'tu-panel'; panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', 'Chat with us');
    panel.innerHTML =
      '<div class="tu-head"><b>Chat with us</b><span>Live team · 7 AM–7 PM · usually replies in a minute</span>' +
      '<button type="button" class="tu-x" aria-label="Close">×</button></div>' +
      '<div class="tu-log"><div class="tu-m tu-in">Hi! 👋 How can we help? Tell us which appliance and what\'s going on.</div></div>' +
      '<form class="tu-form" novalidate>' +
      '<div class="tu-who"><input name="name" placeholder="Your name" autocomplete="name" maxlength="80">' +
      '<input name="phone" type="tel" placeholder="Mobile (optional)" autocomplete="tel" maxlength="20">' +
      '<label class="tu-c"><input type="checkbox" name="consent" style="width:auto;margin-top:2px"> If I leave the page, ' + BRAND +
      ' may text me the reply. Msg &amp; data rates may apply. Reply STOP to opt out.</label></div>' +
      '<input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;width:1px;height:1px" aria-hidden="true">' +
      '<div class="tu-row"><textarea name="message" rows="2" placeholder="Type your message…" maxlength="1500"></textarea><button type="submit" aria-label="Send">➤</button></div>' +
      '<div class="tu-msg" aria-live="polite"></div></form>';
    document.body.appendChild(panel); document.body.appendChild(btn);
    var log = panel.querySelector('.tu-log'), form = panel.querySelector('form'), msg = panel.querySelector('.tu-msg'), who = panel.querySelector('.tu-who'), badge = btn.querySelector('.tu-badge');
    if (started) who.style.display = 'none';
    function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
    function add(m) {
      if (seen[m.id]) return; seen[m.id] = 1;
      if (m.incoming && m.id.indexOf('tmp') !== 0) { var tmps = log.querySelectorAll('.tu-tmp'); for (var k = 0; k < tmps.length; k++) if (tmps[k].getAttribute('data-b') === m.body) { tmps[k].classList.remove('tu-tmp'); tmps[k].removeAttribute('data-b'); if (m.at > last) last = m.at; return; } }
      var d = document.createElement('div');
      d.className = 'tu-m ' + (m.incoming ? 'tu-out' : 'tu-in') + (m.id.indexOf('tmp') === 0 ? ' tu-tmp' : '');
      if (m.id.indexOf('tmp') === 0) d.setAttribute('data-b', m.body);
      d.innerHTML = (m.by ? '<small>' + esc(m.by) + '</small>' : '') + esc(m.body).replace(/\n/g, '<br>');
      log.appendChild(d); log.scrollTop = log.scrollHeight;
      if (m.id.indexOf('tmp') !== 0 && m.at > last) last = m.at;
      if (!m.incoming && !panel.classList.contains('open')) { unseen++; badge.textContent = unseen; badge.style.display = 'inline-block'; }
    }
    function poll() {
      if (document.visibilityState !== 'visible') return;
      fetch(API + '?sid=' + sid + '&after=' + encodeURIComponent(last), { headers: { Accept: 'application/json' } })
        .then(function (r) { return r.json(); }).then(function (j) { (j.messages || []).forEach(add); }).catch(function () {});
    }
    function schedule() {
      clearTimeout(timer);
      if (!started) return;
      // fast while the chat is open and in use; slow when closed; stop after 20 idle minutes
      if (Date.now() - idleSince > 20 * 60e3) return;
      timer = setTimeout(function () { poll(); schedule(); }, panel.classList.contains('open') ? 4000 : 30000);
    }
    if (started) { poll(); schedule(); }
    btn.addEventListener('click', function () {
      panel.classList.toggle('open'); idleSince = Date.now(); unseen = 0; badge.style.display = 'none';
      if (panel.classList.contains('open')) { track('chat_open'); form.elements.message.focus(); if (started) poll(); }
      schedule();
    });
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
      var tmp = { id: 'tmp' + Date.now(), incoming: true, body: text, at: last };
      add(tmp); f.message.value = ''; idleSince = Date.now();
      fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(payload) })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (x) {
          if (!x.ok) { msg.textContent = (x.j && x.j.error) || 'Could not send — please call ' + PRETTY + '.'; return; }
          if (!started) { started = true; try { localStorage.setItem('tu_started', '1'); } catch (e) {} who.style.display = 'none'; track('chat_sent');
            var d = document.createElement('div'); d.className = 'tu-note'; d.textContent = 'Thanks! A team member will reply here in a moment.'; log.appendChild(d); log.scrollTop = log.scrollHeight; }
          schedule();
        })
        .catch(function () { msg.textContent = 'Could not send — please call ' + PRETTY + '.'; });
    });
  });
})();
