"""Check every prediction, with abstentions scored separately."""
from roots import base, neg, sys, roots
from collections import Counter
from itertools import product

data = {}
for line in open(sys.argv[1]):
    w, *values = line.split()
    assert w not in data
    data[w] = tuple(map(int, values))
panel = (base/'panel/frozen.txt').read_text().splitlines()
words = {s.split()[0] for s in panel}
assert len(panel)==384 and words=={v+''.join(s) for v in roots for s in product('12',repeat=6)}
assert set(data)=={x[:i] for w in words for x in (w,neg(w)) for i in range(14,20)}
prior = {s.split()[0] for s in (base/'predict/results.txt').read_text().splitlines()
         if s.startswith('122')}
assert len(prior)==275 and not any(v.startswith(z) for v in roots for z in prior)


def fails(w):
    d,e,p,q = data[w]
    D,E,P,Q = data[neg(w)]
    return (e==2*d or E==2*D) and (p,q)!=(Q,P)


counts = Counter()
for line in panel:
    w, first, label, *values = line.split()
    c,*predicted = map(int, values)
    actual = data[w][2:]+data[neg(w)][2:]
    assert predicted == [min(c,x) for x in actual], w
    bad = fails(w)
    earlier = any(fails(w[:i]) for i in range(14,19))
    assert earlier == (first=="prior_or_open")
    onset = bad and not earlier
    counts['endpoint',label,bad] += 1
    counts['first',first,onset] += 1
    for guess,result in ((first,onset),(label,bad)):
        if guess in ('failure','match'):
            assert result == (guess=='failure'), w
    if onset or label=='unknown':
        print(w, first, *actual, 'first' if onset else 'other')
for key,value in sorted(counts.items()):
    print(*key,value)
retry = {w:tuple(map(int,v)) for w,*v in map(str.split,(base/'panel/retry.txt').read_text().splitlines())}
assert retry == {x:data[x][2:] for line in panel for w,_,label,*_ in [line.split()]
                 if label == 'unknown' for x in (w,neg(w))}
