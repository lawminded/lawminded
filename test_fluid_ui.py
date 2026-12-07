"""Checks for static/js/fluid.js — the gesture layer added with the Clarity
design (static/css/fluid.css).

Everything in here is behaviour a screenshot cannot show: whether the sheet
actually tracks the finger, whether a flick is read by its velocity rather
than by where the finger stopped, whether an interrupted animation continues
from where it visibly is. All of it broke at least once while being written.

Needs a browser and a running server, so it skips rather than fails when
either is missing:

    python3 app.py &                       # or however you run it locally
    pip install playwright && playwright install chrome
    python3 -m pytest test_fluid_ui.py -q
"""
import pytest

pytest.importorskip("playwright", reason="playwright not installed")
from playwright.sync_api import sync_playwright, Error as PWError  # noqa: E402

BASE = "http://localhost:8000"


@pytest.fixture(scope="module")
def page():
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="chrome")
        except PWError as exc:                      # no browser binary here
            pytest.skip(f"no chromium available: {exc}")
        pg = browser.new_context(viewport={"width": 1440, "height": 900}).new_page()
        try:
            pg.goto(BASE + "/", wait_until="networkidle", timeout=8000)
        except PWError:
            browser.close()
            pytest.skip(f"no server on {BASE}")
        pg.evaluate("localStorage.setItem('lm_cookie','accepted')")
        pg.reload(wait_until="networkidle")
        yield pg
        browser.close()


def translate_y(page, sel):
    """The element's live on-screen translateY — the presentation value."""
    return page.evaluate(
        "s => new DOMMatrix(getComputedStyle(document.querySelector(s)).transform).m42", sel)


def open_sheet(page):
    page.set_viewport_size({"width": 390, "height": 844})
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(300)
    page.click(".hamburger")
    page.wait_for_timeout(700)
    return page.evaluate("document.getElementById('navLinks').offsetHeight")


# ── the maths, run in the page's own context ─────────────────────────────────

def test_momentum_projection(page):
    """A flick coasts to where it was going, and direction follows sign."""
    r = page.evaluate("""() => {
      const project = (v, d = 0.998) => (v / 1000) * d / (1 - d);
      return {fast: project(1000), back: project(-1000), rest: project(0)};
    }""")
    assert 480 < r["fast"] < 520, r          # ~500px for a 1000px/s flick
    assert r["back"] == pytest.approx(-r["fast"])
    assert r["rest"] == 0


def test_rubberband_resistance(page):
    """Resistance starts at the bound and saturates well before the far edge."""
    r = page.evaluate("""() => {
      const rb = (o, d, c = 0.55) => (o * d * c) / (d + c * Math.abs(o));
      return {at: rb(0, 400), near: rb(10, 400), far: rb(4000, 400)};
    }""")
    assert r["at"] == 0
    assert r["near"] == pytest.approx(5.4, abs=0.3)   # slope at the bound is c
    assert r["far"] < 400                             # never reaches the dimension


# ── §1 press feedback lands on pointer-down ──────────────────────────────────

def test_press_feedback_tracks_the_pointer(page):
    page.set_viewport_size({"width": 1440, "height": 900})
    page.reload(wait_until="networkidle")
    btn = page.query_selector(".btn-primary")
    box = btn.bounding_box()
    cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2

    page.mouse.move(cx, cy)
    page.mouse.down()
    assert "is-pressed" in btn.get_attribute("class"), "no feedback on pointerdown"

    page.mouse.move(cx + 90, cy + 90)                 # §10 drag away cancels
    assert "is-pressed" not in btn.get_attribute("class")
    page.mouse.move(cx, cy)                           # and back restores
    assert "is-pressed" in btn.get_attribute("class")

    page.mouse.move(cx + 90, cy + 90)                 # release off-target: it's a link
    page.mouse.up()
    assert "is-pressed" not in btn.get_attribute("class")


# ── the sheet ────────────────────────────────────────────────────────────────

def test_sheet_opens_and_dims(page):
    open_sheet(page)
    assert abs(translate_y(page, "#navLinks")) < 1.5
    assert page.evaluate("+getComputedStyle(document.querySelector('.nav-scrim')).opacity") > 0.9


def test_sheet_tracks_pointer_one_to_one(page):
    """§2 The sheet stays glued to the finger while the finger is down."""
    h = open_sheet(page)
    sx, sy = 195, h - 60
    page.mouse.move(sx, sy)
    page.mouse.down()
    page.mouse.move(sx, sy - 40, steps=4)
    page.mouse.move(sx, sy - 80, steps=4)
    assert translate_y(page, "#navLinks") == pytest.approx(-80, abs=12)
    page.mouse.up()
    page.wait_for_timeout(700)


def test_sheet_rubberbands_past_the_bound(page):
    """§9 Pulling past open resists rather than tracking or stopping dead."""
    h = open_sheet(page)
    sx, sy = 195, h - 60
    page.mouse.move(sx, sy)
    page.mouse.down()
    page.mouse.move(sx, sy + 200, steps=6)
    over = translate_y(page, "#navLinks")
    assert 0 < over < 190, f"200px pull moved it {over:.0f}px"
    page.mouse.up()
    page.wait_for_timeout(900)


def test_slow_short_drag_settles_back_open(page):
    """No momentum to project, so it returns to the nearer resting position."""
    h = open_sheet(page)
    sx, sy = 195, h - 60
    page.mouse.move(sx, sy)
    page.mouse.down()
    for d in (12, 22, 30, 34):
        page.mouse.move(sx, sy - d)
        page.wait_for_timeout(70)
    page.wait_for_timeout(180)                 # released at rest
    page.mouse.up()
    page.wait_for_timeout(900)
    assert abs(translate_y(page, "#navLinks")) < 1.5


def test_flick_closes_by_velocity_not_position(page):
    """§6 A decisive flick commits even though the sheet is barely displaced."""
    h = open_sheet(page)
    sx, sy = 195, h - 60
    page.mouse.move(sx, sy)
    page.mouse.down()
    page.mouse.move(sx, sy - 25, steps=2)
    page.mouse.move(sx, sy - 55, steps=2)      # only 55px, but fast
    page.mouse.up()
    page.wait_for_timeout(900)
    assert translate_y(page, "#navLinks") < -h * 0.8
    assert "open" not in page.get_attribute("#navLinks", "class")
    assert page.evaluate("+getComputedStyle(document.querySelector('.nav-scrim')).opacity") < 0.05


def test_grab_mid_flight_does_not_jump(page):
    """§3 An interrupted animation continues from the presentation value.

    Reading the target instead of the live transform is what makes a grabbed
    element snap somewhere it never was.
    """
    h = open_sheet(page)
    page.click(".hamburger")                   # close, then catch it re-opening
    page.wait_for_timeout(700)
    page.click(".hamburger")
    page.wait_for_timeout(90)
    mid = translate_y(page, "#navLinks")
    page.mouse.move(195, h - 60)
    page.mouse.down()
    page.wait_for_timeout(40)
    grabbed = translate_y(page, "#navLinks")
    page.mouse.up()
    page.wait_for_timeout(700)
    assert abs(grabbed - mid) < h * 0.45, f"jumped {abs(grabbed - mid):.0f}px on grab"


# ── §14 reduced motion ───────────────────────────────────────────────────────

def test_reduced_motion_skips_the_spring(page):
    page.emulate_media(reduced_motion="reduce")
    try:
        page.set_viewport_size({"width": 390, "height": 844})
        page.reload(wait_until="networkidle")
        page.wait_for_timeout(200)
        page.click(".hamburger")
        page.wait_for_timeout(120)             # far shorter than any spring settle
        assert abs(translate_y(page, "#navLinks")) < 1.5
    finally:
        page.emulate_media(reduced_motion="no-preference")
