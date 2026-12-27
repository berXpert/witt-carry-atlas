"""Independent integer ghost check, including every scaled-rule failure."""
import sys
from collections import Counter
from check import support, raw, root, run_path, calculate, image


def verify(driver):
    load = run_path(str(root/'prefix/ties.py'))['load']
    sharp = {'2111122111111': (1,1,((3766,2),)), '2111122111112': (1,1,())}
    for w,(A,B) in load(driver,dict.fromkeys(sharp,3766)):
        assert raw(A,B,729) == sharp[w]
        print('sharp pair',w,sharp[w])
    sources,mid = calculate()
    expected = {}
    counts = Counter()
    for w,A,B in support['histories'](6):
        s = B[0]
        if not s:
            continue
        G,F = support['read'](A,B)
        predicate = (G[1]+G[0])%3 == G[2] == F[1] == F[2] == 0
        out = image(*mid[w[:-2]],243,*map(int,w[-2:]))
        assert out[:2] == (A[0],s)
        failures = (predicate or bool(out[2])) != (s==int(w[-1]))
        h = out[2][0][0] if out[2] else 3733
        key = ('false positive' if s!=int(w[-1]) else 'false negative') if failures else (
               'early' if h<3698 else 'late' if h<3733 else 'zero')
        counts[key] += 1
        if failures or counts[key] <= 3:
            expected[w] = out
            expected[w[:-2]] = mid[w[:-2]]
            expected[w[:-4]] = sources[w[:-4]]
        if counts[key]==1:
            print(key,w,'trigger',s,'first or sentinel',h)
    assert counts['false negative']==92 and counts['false positive']==50
    precisions = {9:458,11:1303,13:3733}
    jobs = {w:precisions[len(w)]-1 for w in expected}
    for w,(A,B) in load(driver,jobs):
        assert raw(A,B,3**(len(w)//2)) == expected[w], w
    print('verified full classes by direct ghosts at lengths 9,11,13',
          *(sum(len(w)==i for w in jobs) for i in (9,11,13)))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verify(sys.argv[1])
