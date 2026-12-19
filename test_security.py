"""Security regressions worth catching. Run: python3 test_security.py

Each of these guards a fix from the Aug 2026 hardening pass. They are cheap and
assert-only — no framework, no fixtures.
"""
import os
import sys

# Forced, not setdefault: with PRODUCTION=true in the ambient environment (as it
# is on the server) Talisman redirects the test client to https:// before the
# admin-auth check runs, and the results depend on where you ran it from.
os.environ['PRODUCTION'] = 'false'
os.environ.setdefault('DATABASE_PATH', '/tmp/lm-sectest.db')

import app as A


def test_csp_has_no_blanket_https():
    """script-src / connect-src must name origins, never a bare `https:`.

    A blanket https: lets any injected markup pull its payload from any host on
    the internet, which is most of what a CSP is supposed to prevent.
    """
    for ads_on in (False, True):
        csp = A._build_csp(ads_on)
        for directive in ('script-src', 'connect-src'):
            assert 'https:' not in csp[directive], \
                f'{directive} contains blanket https: (ads_on={ads_on})'


def test_csp_is_same_origin_while_ads_are_off():
    csp = A._build_csp(False)
    assert csp['script-src'] == ["'self'", "'unsafe-inline'"], csp['script-src']
    assert csp['connect-src'] == ["'self'"], csp['connect-src']
    assert csp['frame-src'] == ["'none'"], csp['frame-src']


def test_csp_admits_adsense_when_ads_are_on():
    csp = A._build_csp(True)
    assert any('googlesyndication' in s for s in csp['script-src']), \
        'AdSense would be blocked when ads are switched back on'


def test_locked_down_directives_never_loosen():
    for ads_on in (False, True):
        csp = A._build_csp(ads_on)
        assert csp['object-src'] == "'none'"
        assert csp['base-uri'] == "'self'"
        assert csp['frame-ancestors'] == "'self'"
        assert csp['form-action'] == "'self'"


def test_admin_pages_require_login():
    """Every /admin route must bounce an anonymous visitor to the login page."""
    A.app.config['WTF_CSRF_ENABLED'] = False
    client = A.app.test_client()
    admin_routes = [
        r.rule for r in A.app.url_map.iter_rules()
        if r.rule.startswith('/admin') and 'GET' in r.methods and '<' not in r.rule
    ]
    assert len(admin_routes) > 5, f'expected a real admin surface, found {admin_routes}'
    for rule in admin_routes:
        if rule in ('/admin/login', '/admin/logout'):
            continue
        resp = client.get(rule)
        assert resp.status_code in (302, 308), f'{rule} returned {resp.status_code}, not a redirect'
        assert '/admin/login' in resp.headers.get('Location', ''), \
            f'{rule} did not redirect to the login page'


def test_dead_upload_route_is_gone():
    """/uploads/templates/<f> served a directory that does not exist. Removed."""
    rules = [r.rule for r in A.app.url_map.iter_rules()]
    assert not any(r.startswith('/uploads/') for r in rules), \
        f'dead upload route is back: {[r for r in rules if r.startswith("/uploads/")]}'


def test_session_cookie_is_hardened():
    assert A.app.config['SESSION_COOKIE_HTTPONLY'] is True
    assert A.app.config['SESSION_COOKIE_SAMESITE'] == 'Lax'
    assert A.app.config['PERMANENT_SESSION_LIFETIME'].total_seconds() <= 8 * 3600


def test_admin_login_fails_closed_without_credentials():
    """With no ADMIN_* configured, no username/password combination may work."""
    saved = (os.environ.pop('ADMIN_USERNAME', None), os.environ.pop('ADMIN_PW_HASH_B64', None))
    try:
        assert A.check_admin('admin', 'admin') is False
        assert A.check_admin('', '') is False
        assert A.check_admin('admin', 'Wine123') is False
    finally:
        if saved[0] is not None:
            os.environ['ADMIN_USERNAME'] = saved[0]
        if saved[1] is not None:
            os.environ['ADMIN_PW_HASH_B64'] = saved[1]


def test_html_sanitiser_strips_script_and_handlers():
    dirty = '<p onclick="steal()">hi</p><script>alert(1)</script><a href="javascript:x()">z</a>'
    clean = A.sanitize_html(dirty)
    assert '<script' not in clean.lower()
    assert 'onclick' not in clean.lower()
    assert 'javascript:' not in clean.lower()


# ── Sep 2026: the newsletter-as-spam-relay campaign ─────────────────────────
# A bot mass-subscribed harvested iCloud addresses with the payload in the NAME
# field, so the welcome email greeted them with the spammer's Telegram link and
# carried it out from hello@lawminded.in. These guard each layer of that fix.

REAL_PAYLOAD = 'Taylor Swift recommends https://telegram.me/s/Recommended_by_the_Stars#2417146023'


def test_a_link_in_the_name_is_spam_on_every_form():
    """The exact payload used in the campaign, plus the shapes around it."""
    assert A.looks_like_spam(REAL_PAYLOAD, 'victim@icloud.com', '') is True
    assert A.looks_like_spam('Shifu recommends https://telegram.dog/s/x', 'v@icloud.com', '') is True
    assert A.looks_like_spam('Guru www.example.com', 'v@icloud.com', '') is True


def test_real_names_are_not_treated_as_spam():
    """A false positive here silently bins a real subscriber or enquiry."""
    for good in ('Piyush Kundnani', 'Priya R. Menon', "Liam O'Brien",
                 'Jean-Luc Dupont', 'McDonald', 'DeSouza', 'प्रिया शर्मा'):
        assert A.looks_like_spam(good, 'a@b.com', 'A genuine compliance question.') is False, good


def test_only_a_plausible_name_is_echoed_into_email():
    assert A.safe_display_name(REAL_PAYLOAD) == ''
    assert A.safe_display_name('Bob <b>x</b>') == ''
    assert A.safe_display_name('spam#0373700753') == ''
    assert A.safe_display_name('  Piyush   Kundnani ') == 'Piyush Kundnani'
    assert A.safe_display_name("Liam O'Brien") == "Liam O'Brien"
    assert A.safe_display_name('प्रिया शर्मा') == 'प्रिया शर्मा'
    assert A.safe_display_name('') == ''


def test_newsletter_refuses_a_signup_with_no_dwell_token():
    """No ft token means no email is ever sent — the flood's entry point."""
    A.app.config['WTF_CSRF_ENABLED'] = False
    client = A.app.test_client()
    sent = []
    orig = A.send_branded_email
    A.send_branded_email = lambda **kw: sent.append(kw)
    try:
        r = client.post('/newsletter', data={'name': 'Real Person',
                                             'email': 'nobody@example.com'})
        assert r.status_code == 200, r.status_code
        assert r.get_json()['success'] is True, 'rejection must look like success'
        assert sent == [], f'an email was sent without a dwell token: {sent}'
    finally:
        A.send_branded_email = orig


def test_newsletter_sends_nothing_for_the_spam_payload():
    """Even with a valid token, the payload must not reach an inbox."""
    A.app.config['WTF_CSRF_ENABLED'] = False
    client = A.app.test_client()
    sent = []
    orig_send, orig_ok = A.send_branded_email, A.form_token_ok
    A.send_branded_email = lambda **kw: sent.append(kw)
    A.form_token_ok = lambda t: True          # pretend the bot solved the token
    try:
        r = client.post('/newsletter', data={'name': REAL_PAYLOAD,
                                             'email': 'victim@icloud.com',
                                             'ft': 'x'})
        assert r.get_json()['success'] is True
        assert sent == [], f'the spam payload still went out: {sent}'
    finally:
        A.send_branded_email, A.form_token_ok = orig_send, orig_ok


def test_contact_records_the_page_a_lead_came_from():
    """An enquiry keeps the article path it came from; anything else is dropped."""
    A.app.config['WTF_CSRF_ENABLED'] = False
    client = A.app.test_client()
    orig = A.send_branded_email, A.form_token_ok, A._deliver
    A.send_branded_email = lambda **kw: None
    A.form_token_ok = lambda t: True
    A._deliver = lambda m: None
    try:
        for src, want in (('/article/company-registration', '/article/company-registration'),
                          ('https://evil.example/x', None)):
            email = f'lead{len(src)}@example.com'
            client.post('/contact', data={'name': 'Asha Verma', 'email': email, 'ft': 'x',
                                          'query': 'Need a quote for company registration please.',
                                          'src': src})
            row = A.get_db().execute('SELECT source FROM contact_messages WHERE email=?',
                                     (email,)).fetchone()
            assert row is not None, f'{src}: enquiry was not saved'
            assert row[0] == want, f'{src}: stored {row[0]!r}'
    finally:
        A.send_branded_email, A.form_token_ok, A._deliver = orig


if __name__ == '__main__':
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_')]
    failed = 0
    for t in tests:
        try:
            t()
            print(f'  ok   {t.__name__}')
        except AssertionError as e:
            failed += 1
            print(f'  FAIL {t.__name__}: {e}')
    print(f'\n{len(tests) - failed}/{len(tests)} passed')
    sys.exit(1 if failed else 0)
