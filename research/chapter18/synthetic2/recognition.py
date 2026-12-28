"""Find the longest agreement of each raw child with the mixed target."""
from collections import Counter
from functools import lru_cache
from histories import histories, targets
from stabilizer import envelope, first, step, neg


@lru_cache(None)
def best(e, target):
    bounds = envelope(e, 1134)

    def visit(a, h):
        stop = min(first(bounds, h, 162), 162)
        if a[:stop] != target[:stop]:
            return next(i for i in range(stop) if a[i] != target[i]), ()
        if stop == 162:
            return 162, ()
        return max((i, (c,) + path) for c in range(3)
                   for i, path in [visit(step(a, 1134, h, c), h+1)])

    return max((i, (s,) + path) for s, a in [(1, e), (2, neg(e))]
               for i, path in [visit(a, 1)])


def direct(e, path):
    # Compose the parameter, then accumulate powers after removing t^i.
    def mul(x, y):
        out = [0]*162
        for i, a in enumerate(x):
            if a:
                for j, b in enumerate(y[:162-i]):
                    out[i+j] += a*b
        return [a % 3 for a in out]

    f = [path[0]]
    for h, c in enumerate(path[1:], 1):
        if not c:
            continue
        u = [1]+[0]*(h-1)+[c]
        g = [0]*162
        for a in reversed(f):
            g = [0]+mul(g, u)[:-1]
            g[0] = a
        f = mul(g, u)
    power = [1]
    result = [0]*162
    for i in range(1296):
        if i >= 1134 and e[i-1134]:
            for j, b in enumerate(power[:1296-i]):
                result[i-1134+j] += e[i-1134]*b
        power = mul(power, f)
    return bytes(a % 3 for a in result)


def check():
    raw = {1: {}, 2: {}}
    for s, e, y, prefixes, tail in histories():
        raw[s].setdefault(e, prefixes[0]+tail)
    for sig, target, _, _ in targets():
        if sig[1:] != '110000':
            continue
        s = int(sig[0])
        counts = Counter()
        outsiders = []
        for e, word in raw[s].items():
            i, path = best(e, target)
            counts[1134+i] += 1
            if i < 162:
                outsiders.append((i, word, path, e))
        assert counts == {1134:77, 1188:12, 1288:10, 1296:10}
        i, word, path, e = max(outsiders)
        a = direct(e, path)
        assert a[:i] == target[:i] and a[i] != target[i]
        print(sig, len(raw[s]), sorted(counts.items()))
        print(1134+i, word, path, a[i], target[i])


@lru_cache(None)
def normalized(e, y, target, end, parent_end):
    de, dy = envelope(e, 1134), envelope(y, 324)
    n, q = end-1133, parent_end-323

    def visit(a, b, h):
        stop = min(first(de, h, 162), n)
        if a[:stop] != target[:stop]:
            return
        if stop == n and first(dy, h, 108) >= q:
            yield b[:q]
            return
        for c in range(3):
            yield from visit(step(a, 1134, h, c), step(b, 324, h, c), h+1)

    return {t for a,b in [(e,y), (neg(e),neg(y))] for t in visit(a,b,1)}


def joint_check():
    targets_by_sign = {int(sig[0]): t for sig,t,_,_ in targets() if sig[1:] == '110000'}
    data = Counter()
    groups = {}
    for s,e,y,prefixes,tail in histories():
        target = targets_by_sign[s]
        i, _ = best(e,target)
        if i < 154:
            continue
        for prefix in prefixes:
            data[s,i,prefix[-7:]+tail] += 1
        for end in (1259,1260,1287):
            points = normalized(e,y,target,end,420)
            assert points
            groups.setdefault((s,i,end),set()).update(points)
    print(sorted(data.items()))
    for s in (1,2):
        for end in (1259,1260,1287):
            a,b = (groups[s,i,end] for i in (162,154))
            assert {y[:-1] for y in a} & {y[:-1] for y in b}
            if end == 1259:
                assert a & b
            else:
                assert {y[-1] for y in a} == {0}
                assert {y[-1] for y in b} == {3-s}
            print(s,end,len(a),len(b),len(a & b))


if __name__ == '__main__':
    check()
    joint_check()
