"""Replace em dashes in article prose with ordinary punctuation.

The owner asked (Dec 2026) for no em dashes anywhere on the site: they read as
machine-written. Article text lives in the production database, so the fix runs
there through a migration in database.py, and on every newly seeded article.

A blind swap to commas breaks sentences, so each dash is read in context:
  * a pair around an aside   -> commas, or brackets when the aside has commas
  * after a bold label       -> colon        ("<strong>Term</strong>: meaning")
  * before and/which/because -> comma
  * before a figure or date  -> comma        ("on 23 February, 51 days late")
  * before a new clause      -> full stop    ("...not available. The credit...")
  * anything else            -> colon
"""
import re

_BLOCK = re.compile(r'(\n|<(?:/?(?:p|li|ul|ol|td|th|tr|h[1-6]|div|dt|dd|blockquote|table|caption|figure|figcaption)\b[^>]*|br\s*/?)>)', re.I)
_SENT = re.compile(r'(?<=[a-z0-9)\]%"”’][.?!])\s+(?=[A-Z<"“(₹])')
_DASH = re.compile(r'\s*—\s*')
_TAG = re.compile(r'<[^>]+>')
_WORD = re.compile(r"[A-Za-z₹0-9][\w'’.-]*")

# The aside or reason that follows reads as a continuation of the sentence.
_JOINERS = set('''and but or nor so yet which who whom whose where when while whereas
because since though although unless until however not only even especially including
such usually often typically mostly meaning plus with without as if before after rather
instead just along from for by on in at under within to per via through either neither
than let alone whether whatever whichever wherever whenever regardless despite unlike
like except beyond above below over during between among once now then still also
together too each both'''.split())

# Pronouns that open a fresh independent clause.
_SUBJECT = set('''it they there he she we you i this that these those nothing everything
nobody everyone none'''.split())

# Determiners open either a clause ("the credit is lost") or a noun phrase
# ("a mortgage, pledge or lien"); only a verb in what follows tells them apart.
_DETERMINER = set('''the a an its their our your no some most many all any every one
each both his her'''.split())

_VERB = re.compile(r'''\b(is|are|was|were|has|have|had|does|do|did|can|cannot|could
|will|would|shall|should|may|might|must|isn't|aren't|wasn't|doesn't|don't|didn't|won't
|can't|needs|gets|goes|takes|makes|applies|becomes|remains|requires|decides|follows
|depends|happens|gives|says|lets|lies|sits|comes|holds|pays|survives|fails|fixes|moved
|survived)\b''', re.X | re.I)   # words like "work" or "change" are nouns too often

# A sentence opening with a subordinating word is a dependent lead-in, so a full
# stop after it would leave a fragment behind.
_SUBORD = set('''if when where because although though unless once after before while
since until as whether'''.split())
# A sentence opening with a preposition is a lead-in only until a main verb turns
# up: "For returns filed in 2026, the law..." but "In law, being right isn't
# enough. You also have to be on time."
_PREP = set('''for even by in on at under with without from to'''.split())


def _plain(s):
    return _TAG.sub('', s)


def _first_word(s):
    m = _WORD.search(_plain(s))
    return m.group(0).lower().rstrip('.') if m else ''


def _capitalise(s):
    """Upper-case the first letter of visible text, skipping leading tags."""
    i = 0
    while i < len(s):
        if s[i] == '<':
            j = s.find('>', i)
            if j < 0:
                break
            i = j + 1
        elif s[i].isalpha():
            return s[:i] + s[i].upper() + s[i + 1:]
        elif s[i].isspace() or s[i] in '"“‘(':
            i += 1
        else:
            break
    return s


# Where a noun phrase's own relative clause starts ("a filing that tells..."),
# so a verb after it does not make the phrase a sentence.
_HEAD_END = re.compile(r',|;|\(|\b(that|which|who|whom|whose|where|when|if|until|because|so)\b', re.I)


def _head(s):
    m = _HEAD_END.search(s)
    return s[:m.start()] if m else s


_INNER_SUBJECT = re.compile(r'\b(the|a|an|no|most|everyone|nobody|someone|you|they|he|she|we|i|it|his|her|their|its)\b', re.I)


def _is_clause(rp):
    """Does text opening with a determiner read as a sentence of its own?

    The verb is looked for after the first two words, so "A will" stays a noun.
    A subject inside the phrase before its verb ("a line a growing company can
    pass") marks a clause folded into the noun phrase, so then it takes two
    verbs ("the numbers everyone had memorised did") to make a sentence."""
    rest = ' '.join(_head(_plain(rp)).split()[2:])
    m = _VERB.search(rest)
    if not m:
        return False
    if _INNER_SUBJECT.search(rest[:m.start()]):
        return len(_VERB.findall(rest)) >= 2
    return True


def _single(left, right):
    l, r = left.rstrip(), right.lstrip()
    rp = _plain(r).lstrip()
    if not rp or rp[0] in '.,;:)!?':
        return l + r
    lp = _plain(l).strip()
    lwords = lp.split()
    first = _first_word(r)
    if not lp:
        return r
    if lp.lower() in ('yes', 'no') or re.search(r'</a>\s*$', l, re.I):
        return l + ', ' + r
    if re.search(r'</(strong|b)>\s*$', l, re.I):
        return l + ': ' + r
    if first in _JOINERS:
        return l + ', ' + r
    if rp[0].isdigit() or rp.startswith(('₹', 'Rs', 'INR', 'USD', '$')):
        return l + ', ' + r
    if len(lwords) <= 6 and not _VERB.search(lp):
        return l + ': ' + r
    lead = _first_word(l)
    if (first in _SUBJECT or first in _DETERMINER) and (
            lead in _SUBORD or (lead in _PREP and not _VERB.search(lp))):
        return l + ', ' + r
    if first in _SUBJECT or (first in _DETERMINER and _is_clause(rp)):
        return l + '. ' + _capitalise(r)
    if ': ' in lp:                      # never two colons in one sentence
        return l + ', ' + r
    return l + ': ' + r


def _pair(left, aside, right):
    l, a, r = left.rstrip(), aside.strip(), right.lstrip()
    pa = _plain(a)
    # An aside that is a sentence in itself ("there is ₹58 lakh to report")
    # would leave a comma splice between commas, so it goes in brackets.
    clause = _first_word(a) in _SUBJECT or _VERB.search(pa)
    if clause or re.search(r',\s|;|:', pa):
        return l + ' (' + a + ')' + ('' if not r or r[0] in '.,;:)' else ' ') + r
    if not r or _plain(r)[:1] in '.,;:)':
        return l + ', ' + a + r
    return l + ', ' + a + ', ' + r


def _sentence(s):
    parts = _DASH.split(s)
    if len(parts) == 1:
        return s
    out = parts[0]
    i = 1
    while i < len(parts):
        if i + 1 < len(parts):          # two dashes left in this sentence: an aside
            out = _pair(out, parts[i], parts[i + 1])
            i += 2
        else:
            out = _single(out, parts[i])
            i += 1
    return out


def _segment(seg):
    if '—' not in seg:
        return seg
    if seg.strip() == '—':              # an empty table cell's marker
        return seg.replace('—', '-')
    pieces = _SENT.split(seg)
    seps = _SENT.findall(seg)
    out = _sentence(pieces[0])
    for sep, p in zip(seps, pieces[1:]):
        out += sep + _sentence(p)
    return out


# The Act's own words, quoted in a CA Foundation note, keep their dashes: they
# are the exact text of the law, like the statute on the Companies Act pages.
ACT_QUOTE = re.compile(r'(<blockquote class="act-quote">.*?</blockquote>)', re.S)


def undash(text):
    """The same text with every em dash replaced by ordinary punctuation, except
    inside an act-quote block."""
    if not text or '—' not in text:
        return text
    return ''.join(p if i % 2 else _undash(p) for i, p in enumerate(ACT_QUOTE.split(text)))


def _undash(text):
    chunks = _BLOCK.split(text)
    return ''.join(c if i % 2 else _segment(c) for i, c in enumerate(chunks))


# Real sentences from the articles, and what each should become.
EXAMPLES = {
    '<li><strong>A legal remedy</strong> — the law has to provide redress.</li>':
        '<li><strong>A legal remedy</strong>: the law has to provide redress.</li>',
    'Penalties — ₹30 lakh and ₹58 lakh — within a week.':
        'Penalties, ₹30 lakh and ₹58 lakh, within a week.',
    'A contract can look complete — signed, stamped, full of clauses — and still fail.':
        'A contract can look complete (signed, stamped, full of clauses) and still fail.',
    'It filed on 23 February 2024 — 51 days after the deadline.':
        'It filed on 23 February 2024, 51 days after the deadline.',
    'The offences did not go anywhere — the numbers everyone memorised did.':
        'The offences did not go anywhere: the numbers everyone memorised did.',
    'The manufacturer struggles to invoke force majeure at all — and may be in breach.':
        'The manufacturer struggles to invoke force majeure at all, and may be in breach.',
    '<td>Yes — payment for something</td>': '<td>Yes, payment for something</td>',
    '<td>—</td>': '<td>-</td>',
    '<p>Penalties — ₹30 lakh and ₹58 lakh — within a week.</p><blockquote class="act-quote"><p>the acceptance must—</p></blockquote>':
        '<p>Penalties, ₹30 lakh and ₹58 lakh, within a week.</p><blockquote class="act-quote"><p>the acceptance must—</p></blockquote>',
    'Every company creates a charge to back a debt — a mortgage, pledge or lien.':
        'Every company creates a charge to back a debt: a mortgage, pledge or lien.',
    'Form PAS-3 is the return of allotment — a filing that tells the Registrar.':
        'Form PAS-3 is the return of allotment: a filing that tells the Registrar.',
    'The difference is rarely the purchase — it is whether the supplier filed.':
        'The difference is rarely the purchase. It is whether the supplier filed.',
    'It is not a NIL return — there is ₹58 lakh to report — and needs no certificate.':
        'It is not a NIL return (there is ₹58 lakh to report) and needs no certificate.',
    "In law, being right isn't enough — you also have to be on time.":
        "In law, being right isn't enough. You also have to be on time.",
    'Trust: a trustee holds the assets for your beneficiaries — the instrument for control.':
        'Trust: a trustee holds the assets for your beneficiaries, the instrument for control.',
    'Keep control now and decide later — a will.': 'Keep control now and decide later: a will.',
    'Borrowings cross ₹50 crore — a line a growing company can pass unnoticed.':
        'Borrowings cross ₹50 crore: a line a growing company can pass unnoticed.',
    'The offences did not go anywhere — the numbers everyone had memorised did.':
        'The offences did not go anywhere. The numbers everyone had memorised did.',
    'The company does nothing — but the filings keep going.':
        'The company does nothing, but the filings keep going.',
    'For returns filed in 2026 for income earned last year — the law sorts taxpayers.':
        'For returns filed in 2026 for income earned last year, the law sorts taxpayers.',
}


if __name__ == '__main__':
    for src, want in EXAMPLES.items():
        got = undash(src)
        assert got == want, f'\n{src}\n got  {got}\n want {want}'
    print('undash ok')
