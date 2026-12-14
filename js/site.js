// CRIPTOGRAFIA — shared behaviour: EN/PT switch (remembered), reveal on scroll, smooth anchors.
(function () {
  var KEY = 'criptografia-lang';
  function setLang(l) {
    document.body.classList.remove('en', 'pt');
    document.body.classList.add(l);
    document.documentElement.lang = l === 'pt' ? 'pt-BR' : 'en';
    ['en', 'pt'].forEach(function (x) {
      var b = document.getElementById('btn-' + x);
      if (b) b.classList.toggle('active', x === l);
    });
    try { localStorage.setItem(KEY, l); } catch (_) {}
  }
  window.setLang = setLang;
  var q = new URLSearchParams(location.search).get('lang');
  var saved = null; try { saved = localStorage.getItem(KEY); } catch (_) {}
  var guess = (navigator.language || '').toLowerCase().indexOf('pt') === 0 ? 'pt' : 'en';
  setLang(q === 'pt' || q === 'en' ? q : saved || guess);

  document.querySelectorAll('[data-set-lang]').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.getAttribute('data-set-lang')); });
  });

  if ('IntersectionObserver' in window) {
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e, i) {
        if (e.isIntersecting) { setTimeout(function () { e.target.classList.add('visible'); }, i * 80); obs.unobserve(e.target); }
      });
    }, { threshold: 0.1 });
    document.querySelectorAll('.reveal').forEach(function (el) { obs.observe(el); });
  } else {
    document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('visible'); });
  }

  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var t = document.querySelector(a.getAttribute('href'));
      if (t) { e.preventDefault(); t.scrollIntoView({ behavior: 'smooth' }); }
    });
  });

  var y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
})();

// Hologram tilt: follows the pointer over the hero (index.html only).
(function () {
  var stage = document.querySelector('.holo-stage');
  if (!stage || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
  var hero = stage.closest('section') || document.body;
  hero.addEventListener('pointermove', function (e) {
    var r = stage.getBoundingClientRect();
    var x = (e.clientX - (r.left + r.width / 2)) / r.width, y = (e.clientY - (r.top + r.height / 2)) / r.height;
    stage.style.setProperty('--ty', (x * 14).toFixed(2) + 'deg');
    stage.style.setProperty('--tx', (-y * 10).toFixed(2) + 'deg');
  });
  hero.addEventListener('pointerleave', function () { stage.style.setProperty('--ty', '0deg'); stage.style.setProperty('--tx', '0deg'); });
})();
