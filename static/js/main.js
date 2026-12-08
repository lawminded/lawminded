// ─── Theme ───────────────────────────────────────────────────────────────────
// A switch: sun on the left, moon on the right. A click changes the colours at
// once (owner: no waiting) while the knob stretches across to its new side in
// CSS (.to-dark / .to-light keyframes). JS flips the attribute, keeps
// aria-checked (on = dark) in step and persists the choice.
function syncThemeSwitch() {
  const btn = document.getElementById('themeBtn');
  if (btn) btn.setAttribute('aria-checked', String(document.body.getAttribute('data-theme') !== 'light'));
}
document.addEventListener('DOMContentLoaded', syncThemeSwitch);
function toggleTheme() {
  const b = document.body;
  const btn = document.getElementById('themeBtn');
  const next = b.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
  b.setAttribute('data-theme', next);
  document.documentElement.setAttribute('data-theme', next);
  localStorage.setItem('lm_theme', next);
  syncThemeSwitch();
  if (!btn) return;
  // The class stays on after the animation: its last frame is the knob's
  // resting place for that theme, and the next click swaps it.
  btn.classList.remove('to-dark', 'to-light');
  void btn.offsetWidth;            // restart the animation on a quick second click
  btn.classList.add('to-' + next);
}
// Initial theme is applied pre-paint by an inline script in base.html (default
// dark; a saved 'light'/'dark' choice wins) — no flash, so nothing to do here.

// ─── Nav ─────────────────────────────────────────────────────────────────────
function toggleNav() {
  document.getElementById('navLinks').classList.toggle('open');
}

// ─── Tabs ────────────────────────────────────────────────────────────────────
function switchTab(id, btn) {
  document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  const el = document.getElementById('tab-' + id);
  if (el) el.classList.add('active');
  if (btn) btn.classList.add('active');
}

// ─── FAQ ─────────────────────────────────────────────────────────────────────
function toggleFaq(el) {
  el.classList.toggle('open');
}

// ─── Cookie ──────────────────────────────────────────────────────────────────
function acceptCookie() { setCookieChoice('accepted'); }
function declineCookie() { setCookieChoice('declined'); }
function setCookieChoice(value) {
  const banner = document.getElementById('cookieBanner');
  if (banner) banner.classList.add('hidden');
  localStorage.setItem('lm_cookie', value);
}
if (localStorage.getItem('lm_cookie')) {
  const banner = document.getElementById('cookieBanner');
  if (banner) banner.classList.add('hidden');
}

// ─── Scroll hint (hide once the user scrolls) ──────────────────────────────────
(function () {
  const hint = document.getElementById('scrollHint');
  if (!hint) return;
  window.addEventListener('scroll', function () {
    if (window.scrollY > 40) {
      hint.style.opacity = '0';
      hint.style.pointerEvents = 'none';
    } else {
      hint.style.opacity = '1';
    }
  }, { passive: true });
})();

// ─── Share modal ───────────────────────────────────────────────────────────────
let shareData = { title: '', url: '' };
function openShare(title, url) {
  shareData.title = title || document.title;
  shareData.url = url || window.location.href;
  const t = document.getElementById('shareTitle');
  if (t) t.textContent = shareData.title;
  const copied = document.getElementById('shareCopied');
  if (copied) copied.classList.remove('show');
  // Show "More options" only if the device supports the native share sheet
  const moreBtn = document.getElementById('shareMoreBtn');
  if (moreBtn) moreBtn.style.display = navigator.share ? 'flex' : 'none';
  document.getElementById('shareOverlay').classList.add('open');
}
function closeShare() {
  document.getElementById('shareOverlay').classList.remove('open');
}
function shareWhatsApp() {
  const text = encodeURIComponent(shareData.title + ' - ' + shareData.url);
  window.open('https://wa.me/?text=' + text, '_blank');
}
function shareCopy() {
  const url = shareData.url;
  const done = () => {
    const copied = document.getElementById('shareCopied');
    if (copied) copied.classList.add('show');
  };
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(url).then(done).catch(fallbackCopy);
  } else {
    fallbackCopy();
  }
  function fallbackCopy() {
    const ta = document.createElement('textarea');
    ta.value = url; document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(ta);
    done();
  }
}
function shareNative() {
  if (navigator.share) {
    navigator.share({ title: shareData.title, url: shareData.url }).catch(() => {});
  }
}

// ─── CSRF helper (token rendered in <meta name="csrf-token">) ───────────────────
function csrfHeaders() {
  var m = document.querySelector('meta[name="csrf-token"]');
  return m ? { 'X-CSRFToken': m.getAttribute('content') } : {};
}

// ─── Download Modal (email capture before every document download) ──────────────
let currentDl = { url: '', name: '' };
function openDlModal(url, name) {
  currentDl = { url: url || '', name: name || '' };
  document.getElementById('dlOverlay').classList.add('open');
  const inp = document.getElementById('dlEmail');
  if (inp) { inp.value = ''; setTimeout(function () { inp.focus(); }, 80); }
}
function closeDlModal() {
  document.getElementById('dlOverlay').classList.remove('open');
}
function dlSubscribeAndDownload() {
  const email = document.getElementById('dlEmail').value.trim();
  if (email && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    const fd = new FormData();
    fd.append('email', email);
    fd.append('template', currentDl.name);
    fetch('/download-request', { method: 'POST', body: fd, headers: csrfHeaders() }).catch(() => {});
  }
  closeDlModal();
  triggerDownload();
}
function dlSkipAndDownload() {
  closeDlModal();
  triggerDownload();
}
function triggerDownload() {
  if (currentDl.url) window.location.href = currentDl.url;
}

// ─── Star rating prompt ──────────────────────────────────────────────────────
// Asked at two moments only: a few seconds after a format download, and when a
// reader who reached the end of a guide comes back to the homepage. At most
// once a visit; after a rating it stays away for a year, after a close 30 days.
(function () {
  var card = document.getElementById('rateCard');
  if (!card) return;
  var KEY = 'lm_rate_until', DAY = 864e5, ctx = {};
  var stars = card.querySelectorAll('.rate-star');

  function store(kind) { try { return window[kind]; } catch (e) { return null; } }
  var ls = store('localStorage'), ss = store('sessionStorage');

  function quiet() {
    if (!ls || !ss) return true;   // storage blocked: never nag
    return ss.getItem('lm_rate_shown') || Date.now() < (+ls.getItem(KEY) || 0);
  }
  function snooze(days) { if (ls) ls.setItem(KEY, Date.now() + days * DAY); }
  function hide() { card.hidden = true; }

  function ask(source, page) {
    if (quiet()) return;
    ss.setItem('lm_rate_shown', '1');
    ctx = { source: source, page: page || location.pathname };
    setTimeout(function () { card.hidden = false; }, 2500);
  }

  function paint(n) {
    stars.forEach(function (s, i) { s.classList.toggle('on', i < n); });
  }
  function chosen() {
    var c = card.querySelector('input[name="rating"]:checked');
    return c ? +c.value : 0;
  }
  stars.forEach(function (s, i) {
    s.addEventListener('mouseenter', function () { paint(i + 1); });
  });
  card.querySelector('.rate-stars').addEventListener('mouseleave', function () { paint(chosen()); });
  card.addEventListener('change', function (e) {
    if (e.target.name !== 'rating') return;
    paint(chosen());
    card.querySelector('.rate-more').hidden = false;
  });
  var rated = false;
  function close() { if (!rated) snooze(30); hide(); }
  card.querySelector('[data-rate-close]').addEventListener('click', close);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !card.hidden) close();
  });
  card.addEventListener('submit', function (e) {
    e.preventDefault();
    var fd = new FormData(card);
    fd.append('source', ctx.source || '');
    fd.append('page', ctx.page || '');
    fetch('/feedback', { method: 'POST', body: fd, headers: csrfHeaders() }).catch(function () {});
    rated = true;
    snooze(365);
    card.querySelector('.rate-ask').hidden = true;
    card.querySelector('.rate-thanks').hidden = false;
    setTimeout(hide, 3000);
  });

  // 1. After a download: the modal path, the preview's link, and any plain link.
  var dl = triggerDownload;
  triggerDownload = function () { dl(); if (currentDl.url) ask('download', currentDl.name); };
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href$="/download"]');
    if (a) ask('download', a.getAttribute('data-dl-name') || a.pathname);
  });

  // 2. A guide read to the end, then back on the homepage.
  var end = document.querySelector('.article-after');
  if (end && ss && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es, o) {
      if (es[0].isIntersecting) { ss.setItem('lm_read_done', location.pathname); o.disconnect(); }
    }).observe(end);
  }
  if (location.pathname === '/' && ss && ss.getItem('lm_read_done')) {
    ask('article', ss.getItem('lm_read_done'));
    ss.removeItem('lm_read_done');
  }
})();

// ─── Contact Form ────────────────────────────────────────────────────────────
function submitForm() {
  const n = document.getElementById('fname');
  const e = document.getElementById('femail');
  const q = document.getElementById('fquery');
  const successEl = document.getElementById('formSuccess');
  const errorEl = document.getElementById('formErrorMsg');

  [n, e, q].forEach(f => f.classList.remove('error'));
  ['fnameErr', 'femailErr', 'fqueryErr'].forEach(id => {
    const el = document.getElementById(id);
    if (el) el.classList.remove('show');
  });
  if (successEl) successEl.classList.remove('show');
  if (errorEl) errorEl.classList.remove('show');

  const hp = document.getElementById('fhp');
  const ft = document.querySelector('#contactForm input[name="ft"]');
  const fd = new FormData();
  fd.append('name', n.value.trim());
  fd.append('email', e.value.trim());
  fd.append('query', q.value.trim());
  fd.append('website', hp ? hp.value : '');
  fd.append('ft', ft ? ft.value : '');   // dwell-time token; server rejects without it

  fetch('/contact', { method: 'POST', body: fd, headers: csrfHeaders() })
    .then(r => r.json())
    .then(data => {
      if (data.success) {
        if (successEl) successEl.classList.add('show');
        n.value = ''; e.value = ''; q.value = '';
      } else {
        const errs = data.errors || {};
        if (errs.name) { n.classList.add('error'); const el = document.getElementById('fnameErr'); if (el) { el.textContent = errs.name; el.classList.add('show'); } }
        if (errs.email) { e.classList.add('error'); const el = document.getElementById('femailErr'); if (el) { el.textContent = errs.email; el.classList.add('show'); } }
        if (errs.query) { q.classList.add('error'); const el = document.getElementById('fqueryErr'); if (el) { el.textContent = errs.query; el.classList.add('show'); } }
      }
    })
    .catch(() => {
      if (errorEl) { errorEl.textContent = 'Something went wrong. Please try again.'; errorEl.classList.add('show'); }
    });
}

// ─── Newsletter ───────────────────────────────────────────────────────────────
function subscribeNewsletter() {
  const nameEl = document.getElementById('nlName');
  const emailEl = document.getElementById('nlEmail');
  const btn = document.getElementById('nlBtn');
  const name = nameEl ? nameEl.value.trim() : '';
  const email = emailEl ? emailEl.value.trim() : '';

  const hp = document.getElementById('nlHp');
  const ft = document.getElementById('nlFt');
  const fd = new FormData();
  fd.append('name', name);
  fd.append('email', email);
  fd.append('website', hp ? hp.value : '');
  // Dwell-time token. The server drops any signup without it, so a real
  // subscriber is silently lost if this is ever omitted here.
  fd.append('ft', ft ? ft.value : '');

  fetch('/newsletter', { method: 'POST', body: fd, headers: csrfHeaders() })
    .then(r => r.json())
    .then(data => {
      if (btn) btn.textContent = data.message;
      if (data.success) {
        if (nameEl) nameEl.value = '';
        if (emailEl) emailEl.value = '';
      }
    })
    .catch(() => {
      if (btn) btn.textContent = 'Something went wrong.';
    });
}

// ─── Act Comparison ──────────────────────────────────────────────────────────
// ─── Global click handlers ────────────────────────────────────────────────────
window.addEventListener('click', e => {
  const dl = document.getElementById('dlOverlay');
  if (dl && e.target === dl) closeDlModal();
  const sh = document.getElementById('shareOverlay');
  if (sh && e.target === sh) closeShare();
});

// ─── Header auto-hide (slide up on scroll down, back on scroll up) ─────────────
(function () {
  var nav = document.getElementById('mainNav');
  if (!nav) return;
  var isHero = nav.classList.contains('nav-hero');
  var hero = document.querySelector('.hero--media');
  var lastY = window.scrollY;
  function heroThreshold() {
    return hero ? Math.max(80, hero.offsetHeight - nav.offsetHeight - 24) : 80;
  }
  function onScroll() {
    var y = window.scrollY;
    if (isHero) {
      var solid = y > heroThreshold();
      nav.classList.toggle('nav-solid', solid);                 // solid white past the hero
      nav.classList.toggle('nav-glass', !solid && y > 8);       // frosted over the hero (not at the very top)
    }
    // Auto-hide: slide up on scroll down, reveal on scroll up.
    if (y > lastY && y > 90) nav.classList.add('nav-hidden');
    else nav.classList.remove('nav-hidden');
    lastY = y;
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();

document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape' && typeof closeShare === 'function') closeShare();
});

// ─── Resolution preview modal ──────────────────────────────────────────────────
function previewResolution(slug) {
  var src = document.getElementById('res-' + slug);
  if (!src) return;
  var name = src.getAttribute('data-title') || 'Preview';
  var url = src.getAttribute('data-download') || '';
  document.getElementById('previewTitle').textContent = name;
  document.getElementById('previewBody').innerHTML = src.innerHTML;
  // The preview's "Download" routes through the email-capture modal too.
  var dl = document.getElementById('previewDownload');
  dl.onclick = function (e) { e.preventDefault(); closePreview(); openDlModal(url, name); };
  document.getElementById('previewOverlay').classList.add('open');
}
// Preview for the real .docx document formats — fetches rendered HTML on demand.
function previewFormat(slug, name, url) {
  var body = document.getElementById('previewBody');
  document.getElementById('previewTitle').textContent = name || 'Preview';
  body.innerHTML = '<p style="text-align:center;color:var(--mid)">Loading preview…</p>';
  var dl = document.getElementById('previewDownload');
  dl.onclick = function (e) { e.preventDefault(); closePreview(); openDlModal(url, name); };
  document.getElementById('previewOverlay').classList.add('open');
  fetch('/format/' + encodeURIComponent(slug) + '/preview')
    .then(function (r) { if (!r.ok) throw new Error('bad status'); return r.text(); })
    .then(function (htmlStr) { body.innerHTML = htmlStr; body.scrollTop = 0; })
    .catch(function () {
      body.innerHTML = '<p style="text-align:center;color:var(--mid)">Preview unavailable. Please download the Word file to view it.</p>';
    });
}
function closePreview() {
  var o = document.getElementById('previewOverlay');
  if (o) o.classList.remove('open');
}
window.addEventListener('click', function (e) {
  var o = document.getElementById('previewOverlay');
  if (o && e.target === o) closePreview();
});
document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape') closePreview();
});

// ─── Article: reading-progress bar ─────────────────────────────────────────────
(function () {
  var bar = document.getElementById('readBar');
  var article = document.getElementById('articleProse');
  if (!bar || !article) return;
  function update() {
    var rect = article.getBoundingClientRect();
    var total = rect.height - window.innerHeight + 120;
    var done = Math.min(Math.max(-rect.top + 120, 0), total);
    var pct = total > 0 ? (done / total) : 0;
    bar.style.transform = 'scaleX(' + pct.toFixed(4) + ')';
  }
  update();
  window.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update, { passive: true });
})();

// ─── Article: auto table of contents from headings ─────────────────────────────
(function () {
  var prose = document.getElementById('articleProse');
  var toc = document.getElementById('toc');
  var list = document.getElementById('tocList');
  if (!prose || !toc || !list) return;
  var heads = [].slice.call(prose.querySelectorAll('h2'));
  if (heads.length < 2) return;            // not worth a TOC for a short piece
  heads.forEach(function (h, i) {
    if (!h.id) h.id = 'sec-' + (i + 1);
    var li = document.createElement('li');
    var a = document.createElement('a');
    a.href = '#' + h.id;
    a.textContent = h.textContent;
    li.appendChild(a);
    list.appendChild(li);
  });
  toc.hidden = false;
})();

// ─── AdSense: reveal a slot when an ad is served, collapse it otherwise ─────────
// filled   -> show the ad and its "Advertisement" label.
// unfilled -> collapse the zone (no empty box).
// blocked / never resolves -> collapse the zone (after a generous wait).
// The zone is left visible + measurable WHILE loading, because collapsing it up
// front (display:none) stops responsive AdSense units from ever filling.
(function () {
  function apply(zone, filled) {
    var container = zone.closest('.ad-container') || zone;
    zone.classList.toggle('is-filled', filled);
    if (container !== zone) container.classList.toggle('is-filled', filled);
    zone.style.display = filled ? '' : 'none';
  }
  [].slice.call(document.querySelectorAll('[data-ad-zone]')).forEach(function (zone) {
    var ins = zone.querySelector('ins.adsbygoogle');
    if (!ins) return;
    function resolve() {
      var status = ins.getAttribute('data-ad-status');
      if (status === 'filled')   { apply(zone, true);  return true; }
      if (status === 'unfilled') { apply(zone, false); return true; }
      return false; // not resolved yet — leave the zone so the ad can still load
    }
    if (resolve()) return;
    var mo = new MutationObserver(function () { if (resolve()) mo.disconnect(); });
    mo.observe(ins, { attributes: true, attributeFilter: ['data-ad-status'] });
    // Ad-blocker / no-response fallback: collapse ONLY if still unresolved after 12s.
    setTimeout(function () {
      if (ins.getAttribute('data-ad-status') == null) { mo.disconnect(); apply(zone, false); }
    }, 12000);
  });
})();


// Terms and privacy: mark the section being read in the side contents list.
document.addEventListener('DOMContentLoaded', () => {
  const links = [...document.querySelectorAll('.doc-toc a')];
  if (!links.length || !('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      links.forEach(a => a.toggleAttribute('aria-current', a.hash === '#' + e.target.id));
    });
  }, { rootMargin: '0px 0px -70% 0px' });   // a heading counts once it reaches the top 30%
  links.forEach(a => { const h = document.getElementById(a.hash.slice(1)); if (h) io.observe(h); });
});
