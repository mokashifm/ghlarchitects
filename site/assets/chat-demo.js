(function () {
  var SCENARIOS = [
    { tag: 'Website chat', steps: [
      ['u', 'Hi, do you offer consultations?'],
      ['a', "Yes, we do! Happy to help. What are you looking to get done?"],
      ['u', 'I need help setting up my CRM.'],
      ['a', 'Got it. Are you already using GoHighLevel?'],
      ['u', 'Yes, but nothing is automated yet.'],
      ['a', "No problem, that's exactly what the call is for. Would Tuesday or Wednesday work better?"],
      ['u', 'Wednesday.'],
      ['ok', "Done. You're booked for Wednesday at 2:00 PM. A confirmation is on its way to your phone and email."],
      ['crm', ['Contact created', 'Tagged: CRM setup', 'Appointment booked', 'Reminders scheduled']]
    ]},
    { tag: 'Instagram DM', steps: [
      ['u', 'How much is a facial?'],
      ['a', 'Our signature facial starts at $120. Is this your first visit with us?'],
      ['u', 'Yes, first time.'],
      ['a', "Welcome! New clients start with a quick skin consult. I have Friday at 11:00 AM or Saturday at 3:00 PM. Which suits you?"],
      ['u', 'Saturday please'],
      ['a', 'Perfect. What is the best phone number for your reminder?'],
      ['u', '(555) 014-2290'],
      ['ok', "You're all set for Saturday at 3:00 PM. We'll text you a reminder the day before."],
      ['crm', ['Contact created from Instagram', 'Phone saved', 'Appointment booked', 'Pipeline: New client']]
    ]},
    { tag: 'SMS', steps: [
      ['u', 'My AC stopped working. Can someone come out?'],
      ['a', "Sorry to hear that! Let's get you sorted. What's the zip code for the property?"],
      ['u', '75201'],
      ['a', "Great, we cover that area. Is the unit blowing warm air, or not turning on at all?"],
      ['u', 'Not turning on at all.'],
      ['a', 'Thanks. Our earliest slot is today between 4 and 6 PM. Should I lock that in?'],
      ['u', 'Yes please'],
      ['ok', "Booked for today, 4–6 PM. A technician will text you when they're on the way."],
      ['crm', ['Opportunity: AC repair', 'Service area matched', 'Job booked', 'Team notified']]
    ]}
  ];

  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function sleep(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

  function init(root) {
    var box = root.querySelector('.cd-msgs'), tag = root.querySelector('.cd-tag'), tabs = root.querySelectorAll('.cd-tab');
    var run = 0, idx = 0, started = false;
    function bottom() { requestAnimationFrame(function () { box.scrollTop = box.scrollHeight; }); }
    function clearTyping() { var t = box.querySelector('.cd-typing'); if (t) t.remove(); }
    function add(kind, val) {
      clearTyping();
      var row;
      if (kind === 'crm') {
        row = el('div', 'cd-crm');
        row.appendChild(el('b', null, 'Updated in GoHighLevel'));
        var ul = el('div', 'cd-steps');
        val.forEach(function (s) { ul.appendChild(el('span', null, s)); });
        row.appendChild(ul);
      } else if (kind === 'typing') {
        row = el('div', 'cd-row ai cd-typing');
        var b = el('div', 'cd-b'); var d = el('span', 'cd-dots');
        d.appendChild(el('i')); d.appendChild(el('i')); d.appendChild(el('i'));
        b.appendChild(d); row.appendChild(b);
      } else {
        row = el('div', 'cd-row ' + (kind === 'u' ? 'me' : 'ai'));
        var bb = el('div', 'cd-b' + (kind === 'ok' ? ' cd-ok' : ''), val);
        if (kind === 'ok') bb.appendChild(el('span', 'cd-booked', 'Appointment booked'));
        row.appendChild(bb);
      }
      box.appendChild(row); bottom();
    }
    function setTab(i) {
      idx = i; tag.textContent = SCENARIOS[i].tag;
      tabs.forEach(function (t, j) { t.classList.toggle('on', j === i); t.setAttribute('aria-selected', j === i ? 'true' : 'false'); });
    }
    async function play(i) {
      var me = ++run; setTab(i); box.innerHTML = '';
      await sleep(600);
      var steps = SCENARIOS[i].steps;
      for (var k = 0; k < steps.length; k++) {
        if (me !== run) return;
        var s = steps[k];
        if (s[0] !== 'u') { add('typing'); await sleep(900); if (me !== run) return; }
        add(s[0], s[1]);
        await sleep(s[0] === 'u' ? 1000 : s[0] === 'crm' ? 4200 : Math.min(2600, 900 + s[1].length * 18));
      }
      if (me === run) play((i + 1) % SCENARIOS.length);
    }
    tabs.forEach(function (t, j) { t.addEventListener('click', function () { play(j); }); });
    var rp = root.querySelector('.cd-replay'); if (rp) rp.addEventListener('click', function () { play(idx); });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es, o) { if (es[0].isIntersecting && !started) { started = true; o.disconnect(); play(0); } }, { threshold: .25 }).observe(root);
    } else { play(0); }
  }
  function boot() { document.querySelectorAll('.cdemo').forEach(init); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
