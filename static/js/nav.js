/* ============================================================
   nav.js — Shared: auto-detect active nav link
   ============================================================ */
(function () {
  const page = window.location.pathname.split('/').pop() || 'home.html';
  document.querySelectorAll('#navLinks a').forEach(function (a) {
    if (a.getAttribute('href') === page) a.classList.add('active');
  });
})();
