/* Site menu and the Find Your Tan chooser. No dependencies. */
(function () {
  var toggle = document.querySelector('.menu-toggle');
  var panel = document.getElementById('site-menu');
  if (toggle && panel) {
    var close = panel.querySelector('.menu-close');
    var last = null;
    function open() {
      last = document.activeElement;
      panel.classList.add('is-open');
      panel.removeAttribute('inert');
      toggle.setAttribute('aria-expanded', 'true');
      document.body.classList.add('menu-open');
      (close || panel).focus();
    }
    function shut() {
      panel.classList.remove('is-open');
      panel.setAttribute('inert', '');
      toggle.setAttribute('aria-expanded', 'false');
      document.body.classList.remove('menu-open');
      if (last && last.focus) last.focus();
    }
    toggle.addEventListener('click', open);
    if (close) close.addEventListener('click', shut);
    document.addEventListener('keydown', function (e) {
      if (!panel.classList.contains('is-open')) return;
      if (e.key === 'Escape') { shut(); return; }
      if (e.key !== 'Tab') return;
      /* Keep focus inside the open menu: everything behind it is covered. */
      var items = panel.querySelectorAll('a[href], button:not([disabled])');
      var first = items[0], end = items[items.length - 1];
      var inside = panel.contains(document.activeElement) && document.activeElement !== panel;
      if (e.shiftKey && (!inside || document.activeElement === first)) { e.preventDefault(); end.focus(); }
      else if (!e.shiftKey && (!inside || document.activeElement === end)) { e.preventDefault(); first.focus(); }
    });
    panel.addEventListener('click', function (e) { if (e.target.closest('a')) shut(); });
  }

  /* Find Your Tan. Logic follows the studio's own guidance: BASE for an
     everyday glow, BUILD for depth and for anyone who pulls warm, BRONZED for
     the warm Evolv experience and a customised finish. */
  var quiz = document.getElementById('tan-quiz');
  if (!quiz) return;
  var out = document.getElementById('tan-result');
  var LEVELS = {
    BASE: { g: '#D6A47A', hi: '#2B1A10', formula: 'Norvell Original', price: '$42',
      why: 'A classic, understated sun-kissed finish. Easy to wear every day and an easy first tan.' },
    BUILD: { g: '#8C5C46', hi: '#FFF4E8', formula: 'Norvell Venetian', price: '$52',
      why: 'A violet-brown, olive-inspired finish with more depth. The one to ask about if you pull warm or have gone orange somewhere else.' },
    BRONZED: { g: '#6A3F25', hi: '#FFF4E8', formula: 'Heated Evolv airbrush', price: '$62',
      why: 'Our signature. Applied warm and custom-finished to your skin tone and the depth you want.' }
  };
  function val(name) { var el = quiz.querySelector('input[name="' + name + '"]:checked'); return el ? el.value : ''; }
  function pick() {
    var depth = val('depth'), warm = val('warm'), when = val('when');
    if (!depth || !warm || !when) return null;
    var level = depth === 'subtle' ? 'BASE' : depth === 'deeper' ? 'BUILD' : 'BRONZED';
    if (warm === 'yes' && level === 'BASE') level = 'BUILD';
    if (when === 'event' && level === 'BASE') level = 'BUILD';
    return { level: level, warm: warm, when: when };
  }
  function render() {
    var r = pick();
    if (!r) { out.hidden = true; return; }
    var L = LEVELS[r.level];
    out.style.setProperty('--g', L.g);
    out.style.setProperty('--hi', L.hi);
    var extra = '';
    if (r.warm === 'yes' && r.level === 'BRONZED') extra += ' Tell us you pull warm at your appointment and we will tailor the shade around it.';
    if (r.warm === 'unsure') extra += ' Not sure how your skin takes color? We will talk it through before we spray.';
    if (r.when === 'event') extra += ' Big day coming? Book a trial a few weeks out.';
    out.querySelector('[data-r="name"]').textContent = r.level;
    out.querySelector('[data-r="formula"]').textContent = L.formula + ' · ' + L.price + ' a tan';
    out.querySelector('[data-r="why"]').textContent = L.why + extra;
    var bridal = out.querySelector('[data-r="bridal"]');
    if (bridal) bridal.hidden = r.when !== 'event';
    out.hidden = false;
  }
  quiz.addEventListener('change', render);
})();
