/* Owen Research — 인터랙션 */
(function () {
  'use strict';

  /* ---------- 모바일 메뉴 ---------- */
  var toggle = document.querySelector('.nav-toggle');
  var mobileNav = document.getElementById('mobileNav');
  if (toggle && mobileNav) {
    toggle.addEventListener('click', function () {
      var open = mobileNav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    mobileNav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { mobileNav.classList.remove('is-open'); }
    });
  }

  /* ---------- 상단 진행바 + 맨 위로 ---------- */
  var progress = document.querySelector('.progress');
  var toTop = document.querySelector('.to-top');
  function onScroll() {
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    var y = h.scrollTop || window.pageYOffset;
    if (progress && max > 0) { progress.style.width = Math.min(100, (y / max) * 100) + '%'; }
    if (toTop) { toTop.classList.toggle('is-on', y > 600); }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (toTop) { toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); }); }

  /* ---------- 목차 스크롤 스파이 ---------- */
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll('.side__toc a, .toc-mobile .side__toc a'));
  if (tocLinks.length) {
    var heads = tocLinks.map(function (a) {
      var id = a.getAttribute('href').slice(1);
      return document.getElementById(id);
    }).filter(Boolean);
    var spy = function () {
      var best = null, bestTop = -Infinity;
      heads.forEach(function (h) {
        var t = h.getBoundingClientRect().top - 120;
        if (t <= 0 && t > bestTop) { bestTop = t; best = h; }
        if (t > 0 && best === null && bestTop === -Infinity) { /* before first */ }
      });
      if (!best) { best = heads[0]; }
      tocLinks.forEach(function (a) {
        a.classList.toggle('is-active', a.getAttribute('href') === '#' + best.id);
      });
    };
    window.addEventListener('scroll', spy, { passive: true });
    spy();
    tocLinks.forEach(function (a) {
      a.addEventListener('click', function () {
        var el = document.getElementById(a.getAttribute('href').slice(1));
        if (el) { el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
      });
    });
  }

  /* ---------- 글자 크기 ---------- */
  var body = document.querySelector('.article-body');
  var sizes = ['font-md', 'font-lg', 'font-xl'];
  var cur = 0;
  function applySize(i) {
    if (!body) return;
    body.classList.remove('font-md', 'font-lg', 'font-xl');
    if (i >= 0) { body.classList.add(sizes[Math.min(i, sizes.length - 1)]); }
    cur = i;
    try { localStorage.setItem('or.font', String(i)); } catch (e) {}
  }
  var saved = -1;
  try { saved = parseInt(localStorage.getItem('or.font') || '-1', 10); } catch (e) {}
  if (!isNaN(saved) && saved >= -1) { applySize(saved); }
  document.querySelectorAll('[data-font]').forEach(function (b) {
    b.addEventListener('click', function () {
      var mode = b.getAttribute('data-font');
      if (mode === 'up') { applySize(Math.min(cur + 1, sizes.length - 1)); }
      else if (mode === 'down') { applySize(Math.max(cur - 1, -1)); }
      else { applySize(-1); }
    });
  });

  /* ---------- 공감 ---------- */
  document.querySelectorAll('[data-feedback]').forEach(function (box) {
    var buttons = box.querySelectorAll('[data-vote]');
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        buttons.forEach(function (b) { b.classList.remove('is-on'); });
        btn.classList.add('is-on');
        if (!box.querySelector('.feedback__thanks')) {
          var s = document.createElement('span');
          s.className = 'feedback__thanks';
          s.textContent = '감사합니다. 다음 노트에 반영하겠습니다.';
          box.appendChild(s);
        }
        try {
          localStorage.setItem('or.vote.' + location.pathname, btn.getAttribute('data-vote'));
        } catch (e) {}
      });
    });
  });

  /* ---------- 공유 ---------- */
  document.querySelectorAll('[data-share]').forEach(function (b) {
    b.addEventListener('click', function () {
      var url = location.href;
      var title = document.title;
      var mode = b.getAttribute('data-share');
      if (mode === 'copy') {
        var done = function () {
          var old = b.textContent; b.textContent = '복사됨!';
          setTimeout(function () { b.textContent = old; }, 1600);
        };
        if (navigator.clipboard) { navigator.clipboard.writeText(url).then(done, done); }
        else { window.prompt('링크를 복사하세요', url); }
      } else if (mode === 'x') {
        window.open('https://twitter.com/intent/tweet?url=' + encodeURIComponent(url) + '&text=' + encodeURIComponent(title), '_blank', 'noopener');
      } else if (mode === 'native' && navigator.share) {
        navigator.share({ title: title, url: url }).catch(function () {});
      } else { window.prompt('링크를 복사하세요', url); }
    });
  });

  /* ---------- AdSense 미리보기 (?ads=preview) ---------- */
  try {
    if (new URLSearchParams(location.search).get('ads') === 'preview') {
      document.body.classList.add('has-ads');
    }
  } catch (e) {}
})();
