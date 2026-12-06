(function(){
// Booking form
// Bookings go straight to the Proliance CRM; Formspree is only a fallback if the CRM can't be reached.
var BOOKING_ENDPOINT = 'https://www.hub-proliance.com/api/public/landing-booking';
var FALLBACK_ENDPOINT = 'https://formspree.io/f/mqejlbeq';
document.getElementById('bookForm').addEventListener('submit', async (e) => {
  e.preventDefault();
  const form = e.target;
  const data = new FormData(form);
  const msg = document.getElementById('formMsg');
  try {
    let response = await fetch(BOOKING_ENDPOINT, {
      method: 'POST',
      body: data,
      headers: { 'Accept': 'application/json' }
    }).catch(() => null);
    if (!response || !response.ok) {
      response = await fetch(FALLBACK_ENDPOINT, {
        method: 'POST',
        body: data,
        headers: { 'Accept': 'application/json' }
      });
    }
    if (response.ok) {
      if (typeof gtag === 'function') {
        gtag('event', 'conversion', {
          'send_to': 'AW-18560392892/wb06CL_vxrMdELy9pJJF',
          'value': 50.0,
          'currency': 'USD'
        });
      }
      msg.classList.add('active');
      form.reset();
      setTimeout(() => msg.classList.remove('active'), 4000);
    } else {
      alert('Something went wrong. Please call us at (380) 220-8093');
    }
  } catch (error) {
    alert('Something went wrong. Please call us at (380) 220-8093');
  }
});


})();
/* Booking date: from today (New York time) up to 60 days, no Sundays; today's windows that already started are disabled. */
(function () {
  var d = document.getElementById('prefDate'), w = document.getElementById('timeWindow');
  if (!d || !w) return;
  function ny() {
    var p = {}; new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', hourCycle: 'h23' })
      .formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
    return { day: p.year + '-' + p.month + '-' + p.day, h: parseInt(p.hour, 10) };
  }
  function addDays(iso, n) { var t = new Date(iso + 'T12:00:00Z'); t.setUTCDate(t.getUTCDate() + n); return t.toISOString().slice(0, 10); }
  var now = ny(), first = now.day;
  if (now.h >= 17) first = addDays(first, 1);           // after the last window starts → tomorrow
  if (new Date(first + 'T12:00:00Z').getUTCDay() === 0) first = addDays(first, 1); // closed on Sundays
  d.min = first; d.max = addDays(now.day, 60); d.value = first;
  function sync() {
    var t = ny(), today = d.value === t.day, sun = d.value && new Date(d.value + 'T12:00:00Z').getUTCDay() === 0;
    d.setCustomValidity(sun ? 'We are closed on Sundays — please pick another day.' : '');
    for (var i = 0; i < w.options.length; i++) {
      var o = w.options[i], h = o.getAttribute('data-h');
      if (h === null) continue;
      o.disabled = today && parseInt(h, 10) <= t.h;
    }
    if (w.selectedOptions[0] && w.selectedOptions[0].disabled) w.value = '';
  }
  d.addEventListener('change', sync); sync();
})();

/* Google Maps address suggestions for the booking form (US). Falls back to plain typing if Maps is unavailable. */
(function () {
  var KEY = 'AIzaSyC-1EFG2amMPv8OECx9Wr-RaQt9jEMk_Lk';
  var input = document.getElementById('addrInput'), list = document.getElementById('addrList');
  if (!input || !list) return;
  var lib = null, token = null, timer = null, failed = false;
  function load() {
    if (lib) return Promise.resolve(lib);
    return new Promise(function (res, rej) {
      if (window.google && google.maps && google.maps.importLibrary) return res();
      var s = document.createElement('script');
      s.src = 'https://maps.googleapis.com/maps/api/js?key=' + KEY + '&v=weekly&loading=async';
      s.async = true; s.onload = res; s.onerror = rej; document.head.appendChild(s);
    }).then(function wait(n) {
      n = n || 0;
      if (window.google && google.maps && google.maps.importLibrary) return google.maps.importLibrary('places');
      if (n > 50) throw new Error('maps');
      return new Promise(function (r) { setTimeout(r, 100); }).then(function () { return wait(n + 1); });
    }).then(function (l) { lib = l; return l; });
  }
  function hide() { list.style.display = 'none'; list.innerHTML = ''; }
  input.addEventListener('input', function () {
    if (failed) return;
    clearTimeout(timer);
    var q = input.value.trim();
    if (q.length < 3) return hide();
    timer = setTimeout(function () {
      load().then(function (l) {
        token = token || new l.AutocompleteSessionToken();
        return l.AutocompleteSuggestion.fetchAutocompleteSuggestions({ input: q, includedRegionCodes: ['us'], sessionToken: token });
      }).then(function (r) {
        var items = (r.suggestions || []).filter(function (x) { return x.placePrediction; }).slice(0, 5);
        if (!items.length) return hide();
        list.innerHTML = '';
        items.forEach(function (it) {
          var p = it.placePrediction, b = document.createElement('button');
          b.type = 'button';
          b.style.cssText = 'display:block;width:100%;text-align:left;padding:10px 12px;border:0;border-bottom:1px solid #f1f1f1;background:#fff;cursor:pointer;font:inherit;color:#111';
          b.innerHTML = '<strong style="font-weight:600"></strong><br><span style="font-size:12px;color:#6b7280"></span>';
          b.querySelector('strong').textContent = (p.mainText && p.mainText.text) || p.text.text;
          b.querySelector('span').textContent = (p.secondaryText && p.secondaryText.text) || '';
          b.addEventListener('mousedown', function (e) { e.preventDefault(); });
          b.addEventListener('click', function () {
            input.value = p.text.text.replace(/, USA$/, '');
            hide(); token = null;
            var place = p.toPlace();
            place.fetchFields({ fields: ['formattedAddress'] }).then(function () {
              if (place.formattedAddress) input.value = place.formattedAddress.replace(/, USA$/, '');
            }).catch(function () {});
          });
          list.appendChild(b);
        });
        list.style.display = 'block';
      }).catch(function () { failed = true; hide(); });
    }, 250);
  });
  input.addEventListener('blur', function () { setTimeout(hide, 150); });
})();

