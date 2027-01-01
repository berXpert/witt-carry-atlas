"""Single-zero return graph for the strict tree inside 35. No external graph input.

Read README.md alongside this file. Integers 1 and 2 denote signs modulo 3.
Each edges() item gives a prefix-code word and a sufficient postcondition.
None as an order flag means undecided. A missing edge makes no failure claim.
"""

signs = (1, 2)
cap = 6
A = ("Z", 0, "high")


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
    if k == "X":
        return "n", "n", "h"
    if k == "C":
        p, u, v = x[:3]
        if len(x) == 4:
            _tag, w, plus = x[-1]
            if len(w) == 6:
                return "n", "n", "n"
            if b == 0 and len(w) == 2 and plus:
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
    if k in ("C", "X"):
        p, u, v = x[:3]
        p, u = update(b, p, u, a, c)
        kind = "C"
        if v and a == c and a != beta:
            g, sz = v
            if g != -1 or sz:
                kind = "X"
        tags = []
        if len(x) == 4:
            tag, w, plus = x[3]
            for word in tag:
                if word.startswith(w + str(a) + str(c)):
                    tags = [(tag, w + str(a) + str(c), plus)]
                    break
        return ("T", b, kind, p, u, None, *tags)
    if k in ("s", "wide", "mid"):
        return T(b, k)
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
    if k == "fresh":
        # As for j=1. The X test uses t in (5/2,3) here.
        _, _, _, p, u, v = col(beta, 1)
        p, u = update(b, p, u, a, c)
        return ("T", b, "X" if a == c and a != beta else "C", p, u, v)
    if k == "L":
        u, proof = x
        if proof == "bridge":
            proof = None
        if proof is not None:
            delta = 0 if proof in ("direct", "first") else proof
            new = (delta + b * (a - c * b * b)) % 3
            proof = "first" if not new and proof == "direct" else new
        return ("T", b, k, u, proof)
    return T(b, "?")


def remember(t, mode):
    # suffixes in orientation of 1
    a = t[1]
    w = []
    if mode in ("plus", "contact", "high"):
        w += ["111111", "121111"]
    if mode in ("contact", "high"):
        w += ["222111", "222211"]
    if mode == "return":
        g, size = t[-1]
        if g != 0 or size in ("short", "low", "raised"):
            w += ["111111", "121111"]
        if g != -1 or size:
            w += ["222111", "222211", "222122", "222222"]
    if not w:
        return t
    if a == 2:
        w = [v.translate(str.maketrans("12", "21")) for v in w]
    return (*t, (tuple(w), "", mode in ("high", "contact", "plus")))


def return_test(b, a, t, r, x):
    """Record E vs X^3 after 0a, including precision for cancellations."""
    if not b:
        return 1, ("regular" if r in ("h", "L", "s", "fixed") else None)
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
            "hi": "top",
            "high2": "top",
            "earlier": "top",
            "later": "top",
            "edge": "top",
            "top": "top",
        }[z]
    if r and t in ("L", "s", "seven", "mid", "wideN"):
        return g, "low"
    if r and t == "half":
        return g, "raised"
    return g, {"h": "short", "s": "short", "n": "wide", "L": "short", "f": "short"}.get(
        r
    )


def g_edges(e, q):
    """Section 4. Orders e are measured at the T preceding the tie and zero."""
    if e in ("s", "half", "seven", "inter", "n", "L", "f", "wideN", "mid"):
        yield "0", ("Z", 0, "weak")
        for a in signs:
            if e == "s":
                yield str(a), T(a, "s")
            elif e in ("half", "seven", "inter", "n", "mid"):
                extra = {"half": -a * q, "seven": -a}.get(e, 0) % 3
                yield str(a), ("I", 1 if e != "n" else 0, e, extra)
            elif e == "L":
                yield str(a), T((a + q[0]) % 3, "s" if q[1] else "?")
            # The f and wideN intervals may straddle 9/4.
        return

    if e == "3":
        if q in ("3", "regular"):
            yield "0", ("Z", 2, "weak")
        else:
            yield "00", ("Z", 0, "plus")
            for a in signs:
                yield "0" + str(a), T(a, "fresh")
        # The bridge needs kappa < 11/3. The pair reads 1+kappa/3.
        bridge = q in (
            "regular",
            "short",
            "high",
            "wide",
            "low",
            "raised",
            "later",
            "earlier",
            "high2",
        )
        assert bridge or q in ("3", "hi", "top", "edge")
        mode = {"3": "?", "top": "mid", "edge": "wide"}.get(q, "s")
        for a in signs:
            yield str(a) + "0", ("ZL", "bridge" if bridge else None)
            for c in signs:
                yield str(a) + str(c), T(3 - a, mode)
        return

    # e in (3,4). Compare with 10/3, 27/8, 7/2 and 18/5.
    short = e in ("short", "low", "raised")
    long = e in ("hi", "high", "top", "edge", "high2", "later", "earlier")
    assert short or long or e == "wide"
    if e in ("top", "edge", "later"):
        mode = "s"
    elif e in ("high", "earlier"):
        mode = "mid"
    else:
        mode = "inter" if short else "f"
    after_pair = ("T", 0, "seven", None) if e == "high" else T(0, "s" if short else "?")
    yield "00", ("Z", 0, "plus")
    for a in signs:
        yield "0" + str(a), T(a, mode)
        yield str(a) + "00", ("Z", 0, "weak")
        for c in signs:
            yield str(a) + str(c), after_pair
            if short:
                yield str(a) + "0" + str(c), T(c, "s")
            if long:
                yield str(a) + "0" + str(c), ("I", 1, "n", 0)


def tied_zero(t, e, x):
    """Keep just the leading coefficient or delayed order needed on exit."""
    if e == "3":
        return (x[2][1] or "3") if t == "3" else t
    if e == "half":
        return x[1][0]
    if e == "L":
        return tuple(x)
    return 0


def edges(s):
    """All authorized exits, with internal stops included by the local argument."""
    tag, *x = s
    if tag == "Z":
        yield "0", A
        for a in signs:
            yield str(a), remember(col(a, x[0]), x[1])
        return
    if tag == "ZL":
        yield "0", ("Z", 0, "plus")
        for a in signs:
            yield str(a), ("T", a, "L", 3 - a, x[0])
        return
    if tag == "I":
        # Strict interior ratios. A second sign restores the stored parity.
        speed, model, u = x
        for a in signs:
            yield str(a), ("I", -speed, model, u)
        yield "00", ("Z", 0, "plus")
        for a in signs:
            t = T(a, "n")
            if speed == 1:
                t = T(a, "fresh")
            elif model == "half":
                _, _, k, p, (z, w), r = col(a, 1)
                t = ("T", a, k, p, (z, tuple((c, (d + u) % 3) for c, d in w)), r)
            elif model == "seven":
                t = ("T", a, "seven", (-u * a) % 3)
            elif model == "inter":
                t = ("T", a, "inter", 0)
            yield "0" + str(a), t
        return
    if tag == "G":
        yield from g_edges(*x)
        return
    assert tag == "T"
    b, k, *x = x
    t, e, r = unpack(s)
    away = (k in ("C", "X") and (len(x[0]) == 1 or x[0][1][1] == 0)) or (
        t and t != "seven" and k not in ("n", "f")
    )
    yield "00", ("Z", 0, "contact" if away else "plus")
    for a in signs:
        g, sz = return_test(b, a, t, r, x)
        yield "0" + str(a), remember(col(a, 1, (g, sz)), "return")
        if a != b:
            direct = k in ("C", "n", "fresh", "L", "X", "mid", "seven", "inter")
            yield str(a) + "0", ("ZL", "direct" if direct else None)
        elif e and t:
            yield str(a) + "0", ("G", e, tied_zero(t, e, x))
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
