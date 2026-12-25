"""Replay two small certificates from the rank experiment."""
from ranks import responses

t = responses(6, 50)
a, b = (t[int(w, 3)] for w in ('111112', '112112'))
assert a[:49] == b[:49] and a[49] != b[49]
assert len(set(t)) == 729

for sign in (1, 2):
    groups = [[t[int(w+str(sign), 3)] for w in group]
              for group in [('10202','10121','20201'), ('10101','10212','10102')]]
    for group in groups:
        assert sorted(next(i for i,x in enumerate(f) if x) for f in group) == [16,24,28]
    for k in range(50):
        left, right = [sorted(f[k] for f in group) for group in groups]
        if left != right:
            break
    assert k == 18
    print(sign, k, left, right)
