"""Exact digit recovery on the two unit extensions of vertex 709."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
from deep import deep, power, tools


def trits(t):
    return ''.join(map(str, t))


def original(data):
    return {(s, g[:81], e[:81], b) for s, g, e, b in data}


def features(s, g, e):
    v = next((324+j for j, c in enumerate(e[:88]) if c), 412)
    return (s, g[0], g[54], g[72], g[78], g[80], e[54], e[72], e[78], e[80], v)


def group(data, query):
    table = defaultdict(dict)
    for (s, g, e, b), w in data.items():
        table[query(s,g,e)].setdefault(b, w)
    return table


def report(data, name, query):
    table = group(data, query)
    bad = [t for t in table.values() if len(t) > 1]
    print(name, len(table), "ambiguous", len(bad), bad[:1])
    return not bad


def main():
    base = {(s,g,e,b) for w,s,g,e,b in deep(242)}
    data = {}
    for w,s,g,e,b in deep(251):
        data.setdefault((s,g,e,b), w)
    assert original(data) == base and len(base) == 156
    lines = sorted(str(s)+trits(g)+trits(e[54:])+str(b) for s,g,e,b in base)
    print("profiles", len(base), sha256('\n'.join(lines).encode()).hexdigest())
    assert [162+i for i in range(81) if any(g[i] for _,g,_,_ in base)] == [162,216,234,240,242]
    assert [324+i for i in range(81) if any(e[i] for _,_,e,_ in base)] == [378,396,402,404]
    for start in (1,0):
        report(data, ("signed" if not start else "unsigned"),
               lambda s,g,e: features(s,g,e)[start:4] + (e[54],))
    for j in range(404,412):
        def clipped(s,g,e):
            f = features(s,g,e)
            return f[:-1] + (min(j+1,f[-1]),)
        assert report(data, "order through "+str(j), clipped) == (j == 411)
    min_e = []
    for i in range(242,252):
        for j in range(404,412):
            tab = group(data, lambda s,g,e: (s,g[:i-161],e[:j-323]))
            if all(len(row) == 1 for row in tab.values()):
                min_e.append(j)
                break
    print("least raw E endpoint for g endpoints 242..251", min_e)
    assert min_e == [411,407,407,405,405,405,405,405,405,404]

    tab = group(data, features)
    def sufficient(indices):
        rows = {}
        for key, record in tab.items():
            b, = record
            if rows.setdefault(tuple(key[i] for i in indices), b) != b:
                return False
        return True
    for n in range(12):
        winners = [idx for idx in combinations(range(11),n) if sufficient(idx)]
        if winners:
            break
    print("minimum indices", winners)
    assert winners == [(0,1,2,3,4,6,7,10)]
    minimal = group(data, lambda s,g,e: tuple(features(s,g,e)[j] for j in winners[0]))
    print("decoder keys", len(minimal))
    # Check every representative of the full invariant dictionary independently.
    pair = tools["arc"]["ghost_reader"](411)
    for key, row in tab.items():
        (b,w), = row.items()
        a, z = pair(w)
        s = z[324]
        assert not any(z[:324]) and s and int(w[-1]) == b
        g = [(s*(x+y))%3 for x,y in zip(a,z)]
        e = [(s*y-x)%3 for x,y in zip(power(a,2,3),z)]
        assert not any(e[:324]) and features(s,g[162:],e[324:]) == key
    print("ghost checks", len(tab))
    print("s g162 g216 g234 g240 g242 E378 E396 E402 E404 order digit example")
    for key, row in sorted(tab.items()):
        (b,w), = row.items()
        print(*key, b, w)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
