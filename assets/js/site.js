(function () {
  // header shadow + mobile menu
  var hdr = document.querySelector('.hdr');
  var onScroll = function () { if (hdr) hdr.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var burger = document.querySelector('.burger'), nav = document.querySelector('.nav');
  if (burger && nav) burger.addEventListener('click', function () {
    var open = nav.classList.toggle('open'); burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // reveal on scroll
  var els = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add('in'); }); }

  // count-up numbers
  document.querySelectorAll('[data-count]').forEach(function (el) {
    var target = parseFloat(el.getAttribute('data-count')), done = false;
    var run = function () {
      if (done) return; done = true; var t0 = null, dur = 1400;
      var step = function (t) { if (!t0) t0 = t; var p = Math.min(1, (t - t0) / dur);
        el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    };
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { run(); o.disconnect(); } }).observe(el);
    } else { el.textContent = target; }
  });

  // flow video tabs
  document.querySelectorAll('[data-flows]').forEach(function (box) {
    var vid = box.querySelector('video'), cap = box.querySelector('[data-cap]'), title = box.querySelector('[data-title]');
    box.querySelectorAll('.flow-tabs button').forEach(function (b) {
      b.addEventListener('click', function () {
        box.querySelectorAll('.flow-tabs button').forEach(function (x) { x.classList.remove('on'); });
        b.classList.add('on');
        vid.poster = b.dataset.poster; vid.src = b.dataset.src; vid.play && vid.play().catch(function () {});
        if (cap) cap.textContent = b.dataset.cap; if (title) title.textContent = b.dataset.title;
      });
    });
  });

  // hero video: plays muted in a loop; a click shows the controls and starts it from the beginning
  var hv = document.querySelector('video[data-hero]'), rb = document.querySelector('[data-replay]');
  if (hv && rb) {
    if (window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches) { hv.removeAttribute('autoplay'); hv.pause(); }
    var replay = function () {
      hv.controls = true; hv.loop = false; hv.currentTime = 0; rb.hidden = true;
      var p = hv.play(); if (p) p.catch(function () {});
    };
    hv.addEventListener('click', function (e) { if (!rb.hidden) { e.preventDefault(); replay(); } });
    rb.addEventListener('click', replay);
  }

  // other videos: show the clean poster with a play button; controls appear once it starts
  document.querySelectorAll('.vid video:not([data-hero])').forEach(function (v) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'vid-play';
    b.setAttribute('aria-label', 'Play: ' + v.getAttribute('aria-label'));
    v.controls = false; v.parentNode.appendChild(b);
    var start = function () { if (b.hidden) return; b.hidden = true; v.controls = true; var p = v.play(); if (p) p.catch(function () {}); };
    b.addEventListener('click', start);
    v.addEventListener('click', function (e) { if (!b.hidden) { e.preventDefault(); start(); } });
  });

  // screenshot lightbox
  var shots = [].slice.call(document.querySelectorAll('[data-gallery] .shot'));
  if (shots.length && window.HTMLDialogElement) {
    var d = document.createElement('dialog'), at = 0; d.className = 'lb'; d.setAttribute('aria-label', 'Screenshot');
    d.innerHTML = '<button class="x" aria-label="Close">&times;</button><button class="prev" aria-label="Previous">&lsaquo;</button>' +
      '<button class="next" aria-label="Next">&rsaquo;</button><img alt=""><p></p>';
    document.body.appendChild(d);
    var go = function (i) {
      at = (i + shots.length) % shots.length; var im = d.querySelector('img');
      im.src = shots[at].href; im.alt = shots[at].dataset.cap; d.querySelector('p').textContent = shots[at].dataset.cap;
    };
    shots.forEach(function (s, i) { s.addEventListener('click', function (e) { e.preventDefault(); go(i); d.showModal(); }); });
    d.querySelector('.prev').addEventListener('click', function () { go(at - 1); });
    d.querySelector('.next').addEventListener('click', function () { go(at + 1); });
    d.addEventListener('click', function (e) { if (e.target === d || e.target.className === 'x') d.close(); });
    d.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') go(at - 1); if (e.key === 'ArrowRight') go(at + 1); });
  }

  // contact form -> opens the visitor's email app (no data is sent to any server)
  var f = document.querySelector('[data-mailto]');
  var q = new URLSearchParams(location.search), k = q.get('topic') || q.get('worker');
  if (f && k) [].forEach.call(f.elements.topic.options, function (o) { if (o.getAttribute('data-k') === k) o.selected = true; });
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = function (n) { return (f.elements[n] && f.elements[n].value || '').trim(); };
    var body = 'Name: ' + v('name') + '\nCompany: ' + v('company') + '\nInterested in: ' + v('topic') + '\n\n' + v('message');
    location.href = 'mailto:' + f.getAttribute('data-mailto') + '?subject=' + encodeURIComponent('Digital workers: ' + v('topic')) +
      '&body=' + encodeURIComponent(body);
  });
})();
