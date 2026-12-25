"""Ternary sign reversal. Standard library only, run with assertions."""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ties.check import cube, order


def neg(w):
    return w.translate(str.maketrans('12', '21'))


def square(a, cap):
    width = (4 * len(a)).bit_length() // 8 + 1
    x = int.from_bytes(b''.join(v.to_bytes(width,'little') for v in a), 'little')
    data = (x*x).to_bytes((2*len(a)-1)*width, 'little')
    return [int.from_bytes(data[i:i+width], 'little') % 3
            for i in range(0, min(len(data),cap*width), width)]


def visit(w, state, cap, targets):
    if len(state) == 2:
        a, h = state
        # Zero continuation is enough. Derive both signs from the one-digit identity.
        v = cube(a, 9)
        b = []
        for i,x in enumerate(h):
            delta = x - (v[i] if i<len(v) else 0)
            assert delta % 3 == 0
            b.append((delta//3 - (a[i] if i<len(a) else 0)) % 3)
        yield w,a,b
        return
    for x in range(3):
        if targets and not any(z.startswith(w+str(x)) for z in targets):
            continue
        y = (x,) + state[0][1:]
        tail = []
        for j,h in enumerate(state[1:],1):
            m = 3**(j+1)
            y = cube(y,m)[:cap]
            out = [0]
            for i in range(1,len(h)):
                delta = h[i] - (y[i] if i<len(y) else 0)
                assert delta % 3 == 0
                out.append((delta%m)//3)
            tail.append(tuple(out))
        yield from visit(w+str(x),tail,cap,targets)


def rows(n, cap, targets=None):
    y = (1,1)
    state = []
    for i in range(1,n+3):
        m = 3**(i+1)
        y = cube(y,m)[:cap]
        f = (0,) + y[1:3**i]
        assert all(v%3==0 for v in f)
        state.append(tuple(((-v)%m)//3 for v in f))
    yield from visit('',state,cap,targets)


ORIGINAL = {'1222111','1222211'}
EXCEPTIONS = ORIGINAL | {neg(w) for w in ORIGINAL}


def scan(n,cap):
    ties = {}
    top = 0
    for w,a,b in rows(n,cap):
        d,e = order(a),order(b)
        top = max(top,d,e)
        if w[:-1] in EXCEPTIONS:
            exceptional = '2' if w[:-1] in ORIGINAL else '1'
            delayed = 141 if w[:-1] in ORIGINAL else 145
            expected = 54 if w[-1]=='0' else delayed if w[-1]==exceptional else 108
            assert (d,e)==(expected,162)
        if 2*d!=e:
            continue
        s = square(a,cap)
        p = order([(x-y)%3 for x,y in zip(b,s)])
        m = order([(x+y)%3 for x,y in zip(b,s)])
        assert min(p,m)==e and p!=m
        top = max(top,p,m)
        if w in EXCEPTIONS:
            assert (d,e)==(54,108)
            if w in ORIGINAL:
                assert (p,m,b[141],s[141])==(108,141,1,0)
            else:
                assert (p,m,b[141],s[141],b[145],s[145])==(145,108,2,2,0,1)
        ties[w] = p,m
    bad = {w:x for w,x in ties.items() if ties.get(neg(w))!=x[::-1]}
    counts=Counter(ties.values())
    edges=set(counts)
    if n==9:
        unequal = {e for e in edges if counts[e]!=counts[e[::-1]]}
        assert (len(ties),len(edges),len(bad),len(unequal))==(6266,390,18,10)
        assert len([w for w in bad if w[:7] in EXCEPTIONS])==8
        assert (counts[411,324],counts[324,411])==(15,10)
        assert {e for e in edges if e[::-1] not in edges}=={
            (216,361),(324,415),(324,426),(324,433),(357,216),(423,324)}
        print("unequal multiplicities", sorted((e,counts[e]) for e in unequal))
    print(n,len(ties),len(edges),top,len(bad), sorted(e for e in edges if e[::-1] not in edges),flush=True)
    if n<=8:
        assert set(bad)==(EXCEPTIONS if n==7 else set())
    if bad:
        print(sorted(bad.items()),flush=True)
    return ties


def reentry():
    expected = {}
    for w in ORIGINAL:
        for suffix,p,m,q in [('01',357,216,361),('02',216,324,324),
                             ('11',411,324,415),('12',378,324,378)]:
            expected[w+suffix] = p,m
            expected[neg(w+suffix)] = (m,q) if p > m else (q,p)
    for w,a,b in rows(9,500,expected.copy()):
        s = square(a,500)
        p = order([(x-y)%3 for x,y in zip(b,s)])
        m = order([(x+y)%3 for x,y in zip(b,s)])
        assert (p,m)==expected.pop(w)
    assert not expected


if __name__=='__main__':
    reentry()
    for n in range(1,10):
        scan(n,160 if n<=7 else 400 if n==8 else 800)
