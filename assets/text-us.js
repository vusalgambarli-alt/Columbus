/* "Text us": on a phone it opens the Messages app (iMessage / SMS) to our number; on a computer it shows a short form.
   Form messages go to the Proliance CRM (Website Texts); the team answers by text from the same number. */
(function () {
  var NUMBER = '3802208093', PRETTY = '(380) 220-8093', BRAND = 'Columbus Appliance Repair';
  var ENDPOINT = 'https://www.hub-proliance.com/api/public/site-text';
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
    '.tu-form textarea{min-height:84px;resize:vertical}' +
    '.tu-form label.tu-c{display:flex;gap:7px;font-size:11.5px;color:#6b7280;line-height:1.45}' +
    '.tu-form button{background:#16a34a;color:#fff;border:0;border-radius:8px;padding:12px;font:700 15px Inter,system-ui,sans-serif;cursor:pointer}' +
    '.tu-form button[disabled]{opacity:.6}' +
    '.tu-msg{font-size:13px;color:#b91c1c}.tu-ok{padding:22px 18px;text-align:center;font-size:14.5px;line-height:1.6}';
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
    // computer: a small form
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'tu-btn'; btn.textContent = '💬 Text us';
    var panel = document.createElement('div');
    panel.className = 'tu-panel'; panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', 'Text us');
    panel.innerHTML =
      '<div class="tu-head"><b>Text us</b><span>We reply by text from ' + PRETTY + ' · usually within minutes (7 AM–7 PM)</span>' +
      '<button type="button" class="tu-x" aria-label="Close">×</button></div>' +
      '<form class="tu-form" novalidate>' +
      '<input name="name" placeholder="Your name" autocomplete="name" maxlength="80">' +
      '<input name="phone" type="tel" placeholder="Mobile number *" autocomplete="tel" required maxlength="20">' +
      '<textarea name="message" placeholder="What appliance and what\'s going on? *" required maxlength="1500"></textarea>' +
      '<input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px;width:1px;height:1px" aria-hidden="true">' +
      '<label class="tu-c"><input type="checkbox" name="consent" style="width:auto;margin-top:2px"> I agree to receive text messages from ' + BRAND +
      ' about my request. Msg &amp; data rates may apply. Reply STOP to opt out.</label>' +
      '<div class="tu-msg" aria-live="polite"></div>' +
      '<button type="submit">Send message</button></form>';
    document.body.appendChild(panel); document.body.appendChild(btn);
    btn.addEventListener('click', function () { panel.classList.toggle('open'); track('form_open'); });
    panel.querySelector('.tu-x').addEventListener('click', function () { panel.classList.remove('open'); });
    var form = panel.querySelector('form'), msg = panel.querySelector('.tu-msg');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = form.elements, send = form.querySelector('button[type=submit]');
      var digits = (f.phone.value || '').replace(/\D/g, '');
      msg.textContent = '';
      if (digits.length < 10) { msg.textContent = 'Please enter your mobile number.'; return; }
      if ((f.message.value || '').trim().length < 2) { msg.textContent = 'Please write a short message.'; return; }
      if (!f.consent.checked) { msg.textContent = 'Please tick the box so we can text you back.'; return; }
      send.disabled = true;
      fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ name: f.name.value, phone: f.phone.value, message: f.message.value, website: f.website.value, consent: true }) })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (x) {
          if (!x.ok) { msg.textContent = (x.j && x.j.error) || 'Something went wrong — please call ' + PRETTY + '.'; send.disabled = false; return; }
          track('form_sent');
          form.outerHTML = '<div class="tu-ok"><b>Thanks! Message received.</b><br>We\'ll text you from <b>' + PRETTY + '</b> shortly.<br>' +
            '<span style="font-size:12.5px;color:#6b7280">In a hurry? Call <a href="tel:+1' + NUMBER + '" style="color:#1a3c6e;font-weight:600">' + PRETTY + '</a></span></div>';
        })
        .catch(function () { msg.textContent = 'Could not send — please call ' + PRETTY + '.'; send.disabled = false; });
    });
  });
})();
