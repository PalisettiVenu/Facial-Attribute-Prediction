/* ============================================================
   team.js — Filter buttons + scroll reveal for team page
   ============================================================ */
(function () {

  /* ── Role filter ── */
  var filterBtns = document.querySelectorAll('.filter-btn');
  var cards      = document.querySelectorAll('.team-card');

  filterBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      filterBtns.forEach(function (b) { b.classList.remove('active'); });
      btn.classList.add('active');

      var filter = btn.dataset.filter;
      cards.forEach(function (card) {
        card.style.display = (filter === 'all' || card.dataset.role === filter) ? '' : 'none';
      });
    });
  });

  /* ── Scroll reveal ── */
  var reveals  = document.querySelectorAll('.reveal');
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) entry.target.classList.add('visible');
    });
  }, { threshold: 0.1 });

  reveals.forEach(function (el) { observer.observe(el); });

})();
