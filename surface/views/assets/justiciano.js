/* Prototype behavior for the Justiciano HD views. No data leaves the page. */
(function () {
  var html = document.documentElement;
  var store = window.localStorage;

  /* Accessibility toolbar: text size and contrast persist between views. */
  function applyA11y() {
    var size = (store && store.getItem('j-font')) || '0';
    var contrast = store && store.getItem('j-contrast') === '1';
    html.classList.remove('a11y-font-1', 'a11y-font-2');
    if (size !== '0') html.classList.add('a11y-font-' + size);
    html.classList.toggle('a11y-contrast', contrast);
    document.querySelectorAll('.a11y [data-font]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.font === size); });
    document.querySelectorAll('.a11y [data-contrast]').forEach(function (b) { b.setAttribute('aria-pressed', contrast); });
  }
  document.querySelectorAll('.a11y [data-font]').forEach(function (b) {
    b.addEventListener('click', function () { store && store.setItem('j-font', b.dataset.font); applyA11y(); });
  });
  document.querySelectorAll('.a11y [data-contrast]').forEach(function (b) {
    b.addEventListener('click', function () { store && store.setItem('j-contrast', b.getAttribute('aria-pressed') === 'true' ? '0' : '1'); applyA11y(); });
  });
  applyA11y();

  /* Sidebar drawer on small screens. */
  document.querySelectorAll('[data-drawer]').forEach(function (b) {
    b.addEventListener('click', function () {
      var open = document.body.classList.toggle('drawer-open');
      b.setAttribute('aria-expanded', open);
    });
  });

  document.addEventListener('click', function (e) {
    if (document.body.classList.contains('drawer-open') && !e.target.closest('.side') && !e.target.closest('[data-drawer]')) {
      document.body.classList.remove('drawer-open');
      document.querySelectorAll('[data-drawer]').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
    }
  });

  /* Switches. */
  document.querySelectorAll('[role="switch"]').forEach(function (s) {
    s.addEventListener('click', function () {
      var on = s.getAttribute('aria-checked') !== 'true';
      s.setAttribute('aria-checked', on);
      var label = document.getElementById(s.dataset.state);
      if (label) label.textContent = on ? 'Activado' : 'Desactivado';
    });
  });

  /* Dialogs. */
  document.querySelectorAll('[data-open]').forEach(function (b) {
    b.addEventListener('click', function () {
      var d = document.getElementById(b.dataset.open);
      d.classList.add('open');
      var first = d.querySelector('button');
      if (first) first.focus();
    });
  });
  document.querySelectorAll('[data-close]').forEach(function (b) {
    b.addEventListener('click', function () { b.closest('.scrim').classList.remove('open'); });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.body.classList.remove('drawer-open');
    if (e.key === 'Escape') document.querySelectorAll('.scrim.open').forEach(function (d) { d.classList.remove('open'); });
  });

  /* Composer: sending opens the sample conversation. */
  document.querySelectorAll('form[data-ask]').forEach(function (f) {
    f.addEventListener('submit', function (e) { e.preventDefault(); window.location.href = f.dataset.ask; });
  });

  /* Copy buttons. */
  document.querySelectorAll('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var src = document.getElementById(b.dataset.copy);
      if (navigator.clipboard && src) navigator.clipboard.writeText(src.value || src.innerText);
      var old = b.innerHTML;
      b.textContent = 'Copiado';
      setTimeout(function () { b.innerHTML = old; }, 1600);
    });
  });

  /* State hooks for the screenshot renderer: ?dialog=<id> and ?drawer=1. */
  var params = new URLSearchParams(window.location.search);
  if (params.get('dialog')) { var d = document.getElementById(params.get('dialog')); if (d) d.classList.add('open'); }
  if (params.get('drawer') === '1') document.body.classList.add('drawer-open');
})();

/* Table of contents: mark the section in view. */
(function () {
  var links = document.querySelectorAll('.toc a[href^="#"]');
  if (!links.length || !('IntersectionObserver' in window)) return;
  var obs = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      links.forEach(function (a) { a.setAttribute('aria-current', a.getAttribute('href') === '#' + en.target.id); });
    });
  }, { rootMargin: '-30% 0px -60% 0px' });
  links.forEach(function (a) { var s = document.querySelector(a.getAttribute('href')); if (s) obs.observe(s); });
})();
