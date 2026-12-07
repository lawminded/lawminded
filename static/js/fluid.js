/* =====================================================================
   LAW MINDED — fluid interaction layer
   Loaded after main.js. Additive: it takes over toggleNav() and adds press
   feedback + reveal. Remove the <script> line and main.js behaves as before.

   The rules being implemented are from Apple's "Designing Fluid Interfaces";
   the section numbers in the comments point at them.
   ===================================================================== */
(function () {
  'use strict';

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* ── Spring ───────────────────────────────────────────────────────────
     §4 Behavior over animation. A fixed-duration curve cannot answer new
     input; a spring can, because a new target is just a new target and the
     motion stays continuous through it.

     Parameterised the way Apple parameterises it — damping ratio and
     response, not mass/stiffness/damping:
       damping 1.0  = critically damped, settles without overshoot
       response     = seconds to reach the target, NOT a duration; the spring
                      has no fixed end, its settle time falls out of the maths

     §3 It always integrates from the live presentation value, and re-targeting
     keeps the current velocity, so an interrupt has no discontinuity to jump
     across and a reversal has no brick wall to hit. */
  function Spring(value, onFrame, opts) {
    opts = opts || {};
    this.x = value;
    this.v = 0;
    this.target = value;
    this.zeta = opts.damping == null ? 1 : opts.damping;
    this.omega = 2 * Math.PI / (opts.response || 0.4);
    this.onFrame = onFrame;
    this.onRest = opts.onRest || null;
    this.raf = 0;
    this.last = 0;
  }

  Spring.prototype.setTo = function (v) {          // hard set, kills motion
    this.stop();
    this.x = this.target = v;
    this.v = 0;
    this.onFrame(this.x);
  };

  Spring.prototype.stop = function () {
    if (this.raf) cancelAnimationFrame(this.raf);
    this.raf = 0;
  };

  /* §5 Velocity handoff. The gesture's release velocity becomes the spring's
     initial velocity, so there is no seam between the finger and the
     animation — the element simply keeps going at the speed it was thrown. */
  Spring.prototype.to = function (target, velocity) {
    this.target = target;
    if (velocity != null) this.v = velocity;
    if (reduced.matches) { this.setTo(target); if (this.onRest) this.onRest(); return; }
    if (this.raf) return;                          // already running: re-target only
    this.last = performance.now();
    var self = this;
    this.raf = requestAnimationFrame(function tick(now) {
      var dt = Math.min((now - self.last) / 1000, 0.064);
      self.last = now;

      // Fixed sub-steps: a long frame must not blow the integrator up.
      var steps = Math.max(1, Math.ceil(dt / 0.004));
      var h = dt / steps;
      for (var i = 0; i < steps; i++) {
        var a = -self.omega * self.omega * (self.x - self.target)
                - 2 * self.zeta * self.omega * self.v;
        self.v += a * h;
        self.x += self.v * h;
      }
      self.onFrame(self.x);

      if (Math.abs(self.x - self.target) < 0.1 && Math.abs(self.v) < 0.6) {
        self.x = self.target; self.v = 0;
        self.onFrame(self.x);
        self.raf = 0;
        if (self.onRest) self.onRest();
        return;
      }
      self.raf = requestAnimationFrame(tick);
    });
  };

  /* §6 Momentum projection. Where a flick is *going*, not where the finger
     happened to leave the glass. This is the exponential-decay form from
     Apple's sample code — not the v²/2a from the physics textbook. */
  function project(velocity, decelerationRate) {
    var d = decelerationRate || 0.998;
    return (velocity / 1000) * d / (1 - d);
  }

  /* §9 Rubber-banding. Past a boundary the surface keeps responding but gives
     progressively less. A hard stop reads as frozen; this reads as "there is
     nothing more here, but I still hear you". */
  function rubberband(overshoot, dimension, constant) {
    var c = constant || 0.55;
    return (overshoot * dimension * c) / (dimension + c * Math.abs(overshoot));
  }

  /* Tracks the last few samples so release velocity is a real trend and not
     whatever one jittery final pointermove happened to say. */
  function Tracker() { this.samples = []; }
  Tracker.prototype.push = function (v) {
    var now = performance.now();
    this.samples.push({ v: v, t: now });
    while (this.samples.length > 6 || (this.samples.length > 2 && now - this.samples[0].t > 100)) {
      this.samples.shift();
    }
  };
  Tracker.prototype.velocity = function () {        // px/s
    var s = this.samples;
    if (s.length < 2) return 0;
    var first = s[0], last = s[s.length - 1];
    var dt = (last.t - first.t) / 1000;
    return dt > 0.001 ? (last.v - first.v) / dt : 0;
  };

  /* Most of the controls here are anchors, and a mouse-down plus a few pixels
     of movement on an anchor starts the browser's own link drag — which fires
     pointercancel and rips the gesture away roughly 10px in. That killed both
     the drag-away-and-back press and the whole nav sheet.

     Suppressed only while one of our own gestures is live, so dragging a link
     to the bookmarks bar still works everywhere else on the page. */
  var gestureActive = false;
  document.addEventListener('dragstart', function (e) {
    if (gestureActive) e.preventDefault();
  });

  /* ── §1 Response: feedback on pointer-DOWN ────────────────────────────
     Waiting for click to show a press is the difference between an interface
     that answers you and one that reports back later. §10: ~10px of
     hysteresis, and dragging off cancels while dragging back restores. */
  var PRESSABLE = '.btn-primary,.btn-secondary,.nav-cta,.icon-btn,.theme-btn,' +
                  '.hero-tag,.offer-card,.blog-card,.quick-help a,.template-card,.resource-card,' +
                  '.share-opt,.f-social-btn,.cookie-accept,.cookie-decline,' +
                  '.search-fab,.dl-close,.tab-btn,.nav-links a';

  document.addEventListener('pointerdown', function (e) {
    var el = e.target.closest && e.target.closest(PRESSABLE);
    if (!el || e.button !== 0) return;
    var sx = e.clientX, sy = e.clientY;
    el.classList.add('is-pressed');
    gestureActive = true;

    function move(ev) {
      var out = Math.abs(ev.clientX - sx) > 10 || Math.abs(ev.clientY - sy) > 10;
      el.classList.toggle('is-pressed', !out);
    }
    function end() {
      gestureActive = false;
      el.classList.remove('is-pressed');
      document.removeEventListener('pointermove', move);
      document.removeEventListener('pointerup', end);
      document.removeEventListener('pointercancel', end);
    }
    document.addEventListener('pointermove', move, { passive: true });
    document.addEventListener('pointerup', end);
    document.addEventListener('pointercancel', end);
  }, { passive: true });

  /* ── The mobile nav as a real sheet ───────────────────────────────────
     The one surface on the site worth building properly, because it exercises
     nearly every rule at once: 1:1 tracking (§2), grabbable mid-flight and
     reversible (§3), spring behaviour (§4), velocity handoff (§5), momentum
     projection (§6), symmetric in and out (§7), rubber-band at the bound (§9).

     Geometry: the sheet lives at translateY(-h) closed and translateY(0) open. */
  var sheet = document.getElementById('navLinks');
  var burger = document.querySelector('.hamburger');

  if (sheet && burger) {
    var scrim = document.createElement('div');
    scrim.className = 'nav-scrim';
    scrim.setAttribute('aria-hidden', 'true');
    document.body.appendChild(scrim);

    var height = 0, open = false, dragging = false;

    function measure() { height = sheet.offsetHeight || 380; }

    function paint(y) {
      sheet.style.transform = 'translateY(' + y + 'px)';
      // §12 The scrim tracks the sheet continuously — the dimming is part of
      // the gesture, not a thing that happens once the gesture is over.
      var p = height ? 1 - Math.min(1, Math.abs(y) / height) : 0;
      scrim.style.opacity = p;
      scrim.style.pointerEvents = p > 0.02 ? 'auto' : 'none';
    }

    // §4 A sheet gets a little bounce (Apple ships damping 0.8 / response 0.3
    // for drawers) because it is a physical thing you threw.
    var spring = new Spring(0, paint, {
      damping: 0.82,
      response: 0.34,
      onRest: function () {
        sheet.style.willChange = '';
        if (!open) { sheet.classList.remove('open'); sheet.style.transform = ''; }
      }
    });

    function setOpen(next, velocity) {
      measure();
      open = next;
      burger.setAttribute('aria-expanded', String(open));
      document.body.classList.toggle('nav-open', open);
      if (open) sheet.classList.add('open');       // must be visible to animate out of
      sheet.style.willChange = 'transform';
      spring.to(open ? 0 : -height, velocity);
    }

    // main.js declares toggleNav(); the inline onclick resolves off window at
    // call time, so replacing it here is enough — no template edit needed.
    window.toggleNav = function () { measure(); setOpen(!open); };
    scrim.addEventListener('click', function () { setOpen(false); });

    /* Drag. §2: track from where it was actually grabbed, and keep tracking
       after the pointer leaves the element via setPointerCapture. */
    var startY = 0, startTop = 0, tracker = null, pid = null, decided = false;

    sheet.addEventListener('pointerdown', function (e) {
      if (!open || e.button !== 0) return;
      measure();
      startY = e.clientY;
      // §3 Start from the PRESENTATION value. If the sheet is still flying
      // when it's grabbed, it must continue from where it visibly is — reading
      // the target instead is what makes an interrupt jump.
      startTop = spring.raf ? spring.x : 0;
      spring.stop();
      decided = false;
      dragging = true;
      gestureActive = true;
      tracker = new Tracker();
      tracker.push(startTop);
      pid = e.pointerId;
      sheet.setPointerCapture(pid);
      sheet.style.willChange = 'transform';
    });

    sheet.addEventListener('pointermove', function (e) {
      if (!dragging) return;
      var dy = e.clientY - startY;

      // §10 Hysteresis: below ~10px this is still a tap on a nav link, and
      // committing to a drag early would eat the tap.
      if (!decided) {
        if (Math.abs(dy) < 10) return;
        decided = true;
        sheet.classList.add('is-dragging');
      }

      var y = startTop + dy;
      // §9 Pulling down past open resists instead of stopping dead.
      if (y > 0) y = rubberband(y, height);
      if (y < -height) y = -height + rubberband(y + height, height);

      spring.x = y;
      tracker.push(y);
      paint(y);
    });

    function endDrag() {
      dragging = false;
      gestureActive = false;
      if (pid != null && sheet.hasPointerCapture(pid)) sheet.releasePointerCapture(pid);
      pid = null;
      sheet.classList.remove('is-dragging');
    }

    /* pointercancel is the system taking the gesture away, not the user
       letting go of it. Committing a flick on it would mean the sheet flies
       somewhere nobody asked it to — so it settles back to the state it was
       already in, from wherever it currently sits. */
    function cancel() {
      if (!dragging) return;
      var wasDecided = decided;
      endDrag();
      if (wasDecided) setOpen(open, 0);
      else sheet.style.willChange = '';
    }

    function release() {
      if (!dragging) return;
      endDrag();
      if (!decided) { sheet.style.willChange = ''; return; }   // it was a tap

      var v = tracker.velocity();
      var y = spring.x;

      /* §6 + the reverse/commit rule: a decisive flick is answered by its
         SIGN, not by where the finger stopped. Someone who flicks up from
         two pixels below the top means close, and waiting for them to drag
         past a halfway line to say so is the interface arguing with them.
         Only an indecisive release falls back to the projected endpoint. */
      var next;
      if (Math.abs(v) > 320) {
        next = v > 0;                                     // flung down = open
      } else {
        var projected = y + project(v);
        next = Math.abs(projected - 0) < Math.abs(projected - (-height));
      }

      spring.v = v;                                       // §5 hand the velocity over
      setOpen(next, v);
    }

    sheet.addEventListener('pointerup', release);
    sheet.addEventListener('pointercancel', cancel);

    // A tap on a link inside the sheet still navigates; nothing to cancel.
    window.addEventListener('resize', function () {
      measure();
      if (!open && !spring.raf) { sheet.style.transform = ''; }
    }, { passive: true });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && open) setOpen(false);
    });
  }

  /* ── §12 Scroll edge effect ───────────────────────────────────────────
     A soft fade where content passes under the floating nav, and only where
     it actually overlaps. Over the homepage hero the nav is dark glass on a
     photo, so the light fade is switched off — stacking a light translucent
     surface on another one is exactly what §12 says not to do. */
  var hero = document.querySelector('.hero--media');
  function onScroll() {
    var y = window.scrollY || 0;
    document.body.classList.toggle('is-scrolled', y > 12);
    if (hero) {
      document.body.classList.toggle('on-hero', y < hero.offsetHeight - 120);
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* No scroll-reveal is added here on purpose. style.css already reveals
     content twice over — a native scroll-linked `animation-timeline: view()`
     3D open on the card grids, and main.js's IntersectionObserver `.reveal`
     for headings and prose. A third pass would have been one more thing
     animating the same transform, and the scroll-linked one is already the
     better mechanism. Its easing is retuned in fluid.css instead. */
})();
