"""Single-zero return graph for the strict tree inside 35. No external graph input.

Read README.md alongside this file. Integers 1 and 2 denote signs modulo 3.
Each edges() item gives a prefix-code word and a sufficient postcondition.
None as an order flag means undecided. A missing edge makes no failure claim.
"""

signs = (1, 2)
cap = 6
A = ("Z", 0, "strict")
X_flags = {"X": "P", "Xfast": "early", "Xi": "Pi", "Xm": "Pm"}
below_11_3 = (
    "regular",
    "short",
    "low",
    "raised",
    "fast",
    "wide",
    "high",
    "high2",
    "earlier",
    "later",
)
short = ("short", "low", "raised")
long = ("high", "earlier", "later", "high2", "hi", "top", "edge")
# Suffixes after sign 1. Compare the exact identities in pair_jets.py.
nine = ("21121112", "21121212")
group_A = ("111111", "121111") + tuple(
    p + q
    for p in ("11", "12")
    for q in ("112111", "112211", "221111", "221211", "222211")
)
group_B = ("11212111", "12212111")
group_C = ("222111", "222211")
group_D = ("22111111", "22111211", "22112211")
group_E = ("22211212", "22221212")
group_R = ("222122", "222222")


def col(s, j=0, R=None):
    """Initial interior column, oriented boundary data and optional return test."""
    return (
        "T",
        s,
        "C",
        ((1, 0),),
        (
            -s % 3,
            tuple(
                ((-s * (j + int(h == 2))) % 3, (1 - j - int(h == 2)) % 3)
                for h in range(3)
            ),
        ),
        R,
    )


def update(b, p, u, a, c):
    """Apply one pair. At the precision cap keep only the slope mod z**cap."""
    ell = a - c * b * b

    def f(t, y):
        h = ell * y[0] + c * b * y[1]
        return ((t[0] + h) % 3, (t[1] + b * h) % 3)

    p = tuple(f(t, y) for t, y in zip(p + ((0, 0),), ((0, 0),) + p))
    if len(p) < cap:
        while not any(p[-1]):
            p = p[:-1]
    p = p[:cap]
    if len(p) == cap:
        R = []
        for i, (_, d) in enumerate(p):
            R.append((d - sum(p[j][0] * R[i - j] for j in range(1, i + 1))) % 3)
        return tuple((int(i == 0), x) for i, x in enumerate(R)), None
    assert u is not None
    z, w = u

    def move(i):
        C0, D0 = w[0]
        Cn, Dn = w[min(i + 1, 2)]
        t = z * (ell * C0 + c * b * D0)
        return ((Cn + t) % 3, (Dn - a * (Cn - C0) + b * t) % 3)

    return p, (z, tuple(move(i) for i in range(3)))


def T(b, mode):
    return ("T", b, mode)


def unpack(s):
    """Return t at a tie, e after the tie and zero, and the test flag for 0s."""
    _, b, k, *x = s
    if k in X_flags:
        return "n", X_flags[k], "h"
    if k in ("P", "Pi", "Pm", "early", "fit"):
        return ("P" if k in ("Pi", "Pm") else k), k, "n"
    if k == "residue":
        t = "seven" if x[0] else "inter"
        return t, t, "h"
    if k in ("near", "far"):
        return k, k, "s"
    if k == "C":
        p, u, v = x[:3]
        if len(x) == 4:
            _, w, origin = x[-1]
            if origin == "tau" or (origin == "close" and w == str(b) * 2):
                return "half", "half", "tau"
            if b == 0 and len(w) == 2 and origin == "plus":
                return "half", "half", "fixed"
        if v:
            # g=0 means E>3, g=-1 means E+X³ >3
            g, sz = v
            return (sz if g == 0 else "3", sz if g == -1 else "3", "R")
        if any(t for _, t in p):
            kind = "seven" if p[1][1] else "inter"
            return kind, kind, "h"
        if u:
            eps, w = u
            c, d = w[0]
            if not d and (w[1][0] - c) % 3:
                return None, None, "h"
            if d:
                return "half", "half", "h" if (d - eps * (w[1][0] - c)) % 3 else None
        return None, None, None
    if k in ("seven", "inter"):
        return k, k, "h"
    if k == "L":
        return "L", "L", "L"
    if k == "mid":
        return "mid", "mid", "s"
    if k == "wide":
        return "wideN", "wideN", "s"
    if k == "fresh":
        return "n", "n", "n"
    if k == "s":
        return "s", "s", "s"
    if k == "n":
        return "n", "n", "n"
    if k == "f":
        return "f", "f", "f"
    return None, None, None


def pair(s, a, c):
    """Advance T on ac once the intermediate sign has been certified."""
    _, beta, k, *x = s
    b = (beta - a) % 3
    ell = (a - c * b * b) % 3
    if k in ("P", "early", "Pi", "Pm"):
        if not b:
            return T(b, k)
        if not ell:
            return T(b, "early")
        # Both endpoint vectors vanish at this starting precision.
        p, u = update(b, ((1, 0),), (1, ((0, 0),) * 3), a, c)
        t = ("T", b, "C", p, u, None)
        w = str(a) + str(c)
        return t if beta else (*t, ((w + w,), w, "repeat"))
    if k == "C" or k in X_flags:
        if k in X_flags and not b:
            return T(b, X_flags[k])
        p, u, v = x[:3]
        p, u = update(b, p, u, a, c)
        kind = "C"
        if v and a == c and a != beta:
            g, sz = v
            if g != -1:
                kind = "Xfast"
            elif sz in ("raised", "fast", "high", "high2", "earlier", "later"):
                kind = "Xi"
            elif sz in ("top", "edge"):
                kind = "Xm"
            elif sz:
                kind = "X"
        t = ("T", b, kind, p, u, None)
        if len(x) == 4:
            tests, w, origin = x[3]
            prefix = w + str(a) + str(c)
            if origin == "slow" and a == c and a != beta:
                return (*t, ((), prefix, "tau"))
            if prefix in tests:
                if (
                    prefix in nine
                    or prefix.translate(str.maketrans("12", "21")) in nine
                ):
                    return (*t, ((), prefix, "ninth"))
                return T(b, "early")
            if any(word.startswith(prefix) for word in tests):
                return (*t, (tests, prefix, origin))
        return t
    if k in ("s", "near", "far", "wide", "mid"):
        return T(b, k)
    if k == "residue":
        return ("T", b, k, (x[0] + b * ell) % 3)
    if k in ("seven", "inter"):
        delta = x[0] if k == "seven" else 0
        if b * (a - c * b * b) % 3 == 0:
            return ("T", b, k, delta)
        if delta is None:
            return T(b, "?")
        d = (delta + b * (a - c * b * b)) % 3
        if d:
            return ("T", b, "seven", d)
        return T(b, "?")
    if k in ("fresh", "fit"):
        # As for j=1. The X test uses t in (5/2,3) here.
        _, _, _, p, u, v = col(beta, 1)
        p, u = update(b, p, u, a, c)
        return ("T", b, "Xfast" if a == c and a != beta else "C", p, u, v)
    if k == "L":
        u, proof = x
        return ("T", b, k, u, "direct" if proof == "direct" else None)
    return T(b, "?")


def late_words(size, previous):
    """A second cancellation at order 21. See jet-tests.md."""
    if size not in long:
        return ()
    basic = tuple(w for w in group_A if len(w) == 6 or w.endswith("222211"))
    left = tuple(w for w in group_A if w.endswith(("112111", "112211")))
    right = tuple(w for w in group_A if w.endswith(("221111", "221211")))
    if size != "high":
        return basic + left
    h, old = previous
    if h == 1:
        return basic + right
    assert h == -1
    return left + right + (basic if old in short else ())


def remember(t, mode, previous=None):
    """Only keep prefix tests justified at the start of this sign run."""
    tests = ()
    origin = "other"
    if mode == "return":
        g, size = t[-1]
        tests += group_B
        if g != 0 or size in short:
            tests += group_A
        else:
            tests += late_words(size, previous)
        if g != -1 or size:
            tests += group_C + group_R + group_D
        if g != -1 or size in below_11_3:
            tests += group_E
        if g == -1 and size == "high" and previous[1] in below_11_3:
            origin = "small"
    elif mode != "weak":
        if mode != "middle":
            tests += group_A + group_B
        if mode != "plus":
            tests += group_C
        if mode not in ("high", "base"):
            tests += group_D
        if mode in ("strict", "high", "outer", "middle", "below", "finite", "close"):
            tests += group_E
        if mode in ("strict", "high", "outer", "base", "contact", "plus"):
            origin = "plus"
        if mode == "close":
            origin = "close"
    if origin in ("small", "plus") or mode in ("return", "finite"):
        tests += nine
    if not tests:
        return t
    assert all(not w.startswith(v) for w in tests for v in tests if v != w)
    if t[1] == 2:
        tests = tuple(v.translate(str.maketrans("12", "21")) for v in tests)
    return (*t, (tests, "", origin))


def return_test(b, a, t, r, x):
    """Record E vs X^3 after 0a, including precision for cancellations."""
    if not b:
        return 1, ("regular" if r else None)
    g = 0 if a != b else -1
    if r == "R":
        h, z = x[2]
        if g != h:
            return g, "high"
        return g, {
            None: None,
            "low": "earlier",
            "raised": "later",
            "short": "high2",
            "high": "edge",
            "wide": "hi",
            "fast": "hi",
            "hi": "top",
            "high2": "top",
            "earlier": "top",
            "later": "top",
            "edge": "top",
            "top": "top",
        }[z]
    if r and t in ("L", "s", "near", "far", "seven", "mid", "wideN"):
        return g, "low"
    if t in ("early", "fit"):
        return g, "fast"
    if r and t == "half":
        return g, "raised"
    return g, {"h": "short", "s": "short", "n": "wide", "L": "short", "f": "short"}.get(
        r
    )


def interior(speed, model, u):
    """The two possible ratios in I alternate on further signs."""
    for a in signs:
        yield str(a), ("I", -speed, model, u)
    certain = speed == 1 or model in ("inter", "seven")
    yield "00", ("Z", 0, "contact" if certain else "base")
    for a in signs:
        t = T(a, "n")
        if model == "early" or (model == "half" and speed == 1):
            t = T(a, "fit")
        elif speed == 1:
            t = T(a, "fresh")
        elif model == "half":
            _, _, k, p, (z, w), r = col(a, 1)
            t = ("T", a, k, p, (z, tuple((c, (d + u[0]) % 3) for c, d in w)), r)
            if u[0] == 2 and u[1]:
                t += (((), "", "slow"),)
        elif model == "seven":
            t = ("T", a, "residue" if u[1] else "seven", (-u[0] * a) % 3)
        elif model in ("inter", "Pi"):
            t = ("T", a, "inter", 0)
        elif model in ("mid", "Pm"):
            t = T(a, "mid")
        yield "0" + str(a), t


def g_edges(e, q):
    """Orders e are measured at the T preceding the tie and zero."""
    if e in (
        "s",
        "near",
        "far",
        "half",
        "seven",
        "inter",
        "n",
        "L",
        "f",
        "wideN",
        "mid",
        "early",
        "P",
        "fit",
        "Pi",
        "Pm",
    ):
        zero = (
            "finite"
            if e in ("early", "half", "wideN", "mid", "seven", "inter")
            else "below"
        )
        if e in ("n", "f") or (e == "inter" and not q):
            zero = "middle"
        if e in ("s", "L", "near", "far"):
            zero = "outer"
        yield "0", ("Z", 0, zero)
        for a in signs:
            if e in ("s", "near", "far"):
                yield str(a), T(a, "s")
            if e in ("P", "fit", "Pi", "Pm"):
                yield str(a), ("I", -1, e, 0)
            if e in ("half", "seven", "inter", "n", "mid", "early"):
                u = 0
                if e == "half":
                    u = ((-a * q[0]) % 3, q[1])
                if e == "seven":
                    u = (3 - a, q)
                yield str(a), ("I", 1 if e != "n" else 0, e, u)
            if e == "L":
                yield str(a), T((a + q[0]) % 3, "near" if q[1] else "?")
            # f and wideN may straddle 9/4.
        return
    if e == "3":
        if q in ("3", "regular"):
            yield "0", ("Z", 2, "weak" if q == "3" else "close")
        else:
            yield "00", ("Z", 0, "contact")
            for a in signs:
                yield "0" + str(a), T(a, "fit" if q in short + ("fast",) else "fresh")
        bridge = None
        if q in ("high", "later", "earlier", "high2", "edge", "top"):
            bridge = "direct"
        elif q in below_11_3:
            bridge = "bridge"
        mode = {"3": "?", "hi": "s", "top": "mid", "edge": "wide"}.get(q, "near")
        for a in signs:
            yield str(a) + "0", ("ZL", bridge)
            for c in signs:
                yield str(a) + str(c), T(3 - a, mode)
        return

    # e in (3,4). Compare with 10/3, 27/8, 7/2 and 18/5.
    quick = e in short + ("fast",)
    assert quick or e in long or e == "wide"
    mode = "f"
    if e in ("top", "edge"):
        mode = "near"
    elif e == "later":
        mode = "far"
    elif e in ("high", "earlier"):
        mode = "mid"
    elif quick:
        mode = "inter"
    elif e == "wide":
        mode = "n"
    after = "n"
    if e in short:
        after = "near"
    elif e in ("wide", "fast"):
        after = "wide"
    elif e in ("earlier", "later", "hi", "high2"):
        after = "inter"
    elif e == "top":
        after = "early"
    zero = "middle" if e == "hi" else "outer" if quick else "finite"
    yield "00", ("Z", 0, "outer")
    for a in signs:
        yield "0" + str(a), T(a, mode)
        yield str(a) + "00", ("Z", 0, zero)
        t = T(0, after)
        if e == "high":
            t = ("T", 0, "residue" if q[1] else "seven", a * q[0] % 3)
        for c in signs:
            yield str(a) + str(c), t
            if quick:
                yield (
                    str(a) + "0" + str(c),
                    T(c, "near" if e in ("raised", "fast") else "s"),
                )
            if e in long:
                yield str(a) + "0" + str(c), ("I", 1, "n", 0)


def tied_zero(b, k, t, e, x):
    """Keep the leading coefficient or delayed order needed on exit."""
    if e == "3":
        return (x[2][1] or "3") if t == "3" else t
    if e == "half":
        return (x[1][0], len(x) > 3 and x[3][1] == "" and x[3][2] == "plus")
    if e == "L":
        return tuple(x)
    if e == "inter":
        return k in ("C", "residue")
    if e == "seven":
        return k == "C"
    if e == "high":
        return (b, len(x) > 3 and x[3][2] == "small")
    return 0


def contact(b, k, t, x):
    """Does the two-zero test include the matching orientation too?"""
    if k == "C" and len(x) == 4 and x[-1][2] == "ninth":
        return True
    if not b or (t and t != "seven" and k not in ("n", "f")):
        return True
    if k == "residue" or (k == "seven" and x[0] == 1):
        return True
    if k == "C" or k in X_flags:
        p, u = x[:2]
        if len(p) == 1 or any((p[i][1] + p[i - 1][0]) % 3 for i in range(1, len(p))):
            return True
        if len(p) < cap and p[-1][0]:
            return True
        if u:
            z, w = u
            c, d = w[0]
            return bool((d - z * (w[1][0] + c)) % 3)
    return False


def edges(s):
    """Complete blocks. All intermediate stops are covered in arithmetic.md."""
    tag, *x = s
    if tag == "Z":
        yield "0", A if x[0] == 0 else ("Z", 0, "high")
        for a in signs:
            mode = x[1]
            if len(x) > 2 and x[2] != a:
                mode = "contact"
            yield str(a), remember(col(a, x[0]), mode)
        return
    if tag == "ZL":
        yield "0", ("Z", 0, "outer")
        for a in signs:
            yield str(a), ("T", a, "L", 3 - a, x[0])
        return
    if tag == "I":
        yield from interior(*x)
        return
    if tag == "G":
        yield from g_edges(*x)
        return
    assert tag == "T"
    b, k, *x = x
    t, e, r = unpack(s)
    yield "00", ("Z", 0, "contact") if contact(b, k, t, x) else ("Z", 0, "plus", 3 - b)
    for a in signs:
        g, sz = return_test(b, a, t, r, x)
        previous = x[2] if r == "R" else None
        yield "0" + str(a), remember(col(a, 1, (g, sz)), "return", previous)
        if a != b:
            proof = None
            if k in X_flags or k in (
                "C",
                "n",
                "fresh",
                "residue",
                "L",
                "Pi",
                "Pm",
                "mid",
                "seven",
                "inter",
                "P",
                "early",
                "fit",
                "far",
            ):
                proof = "direct"
            elif k == "near":
                proof = "bridge"
            yield str(a) + "0", ("ZL", proof)
        elif e and t:
            yield str(a) + "0", ("G", e, tied_zero(b, k, t, e, x))
        if a != b or t:
            for c in signs:
                yield str(a) + str(c), pair(s, a, c)


def graph():
    """Enumerate labels in BFS order of complete blocks and check prefix freedom."""
    states = [A]
    ix = {A: 0}
    rows = []
    words = [""]
    for s in states:
        row = {}
        for w, t in edges(s):
            if t not in ix:
                ix[t] = len(states)
                states.append(t)
                words.append(words[ix[s]] + w)
            assert w and set(w) <= set("012") and w not in row
            row[w] = ix[t]
        assert row and not any(w[:j] in row for w in row for j in range(len(w)))
        rows.append(row)
    return states, rows, words
