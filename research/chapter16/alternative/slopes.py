"""Audit the slope bound and classifications using the saved census and regenerated responses."""
from atlas_wire import *
from functools import lru_cache
import sys


def analyze(n, path, A):
    data = np.loadtxt(path/f'sets-{n}.csv.gz', delimiter=',', skiprows=1, dtype=np.int32)
    S, ranks = data[:,:n], data[:,n:]
    F = {int(d): A[d] for d in np.unique(S)}
    if n == 6:
        F[-1] = (F[1925]+F[1934]) % 3
        assert depth(F[-1],6) == 2
        both = np.any(S==1925,1) & np.any(S==1934,1)
        assert both.sum() == 630
        S[both] = np.where(S[both]==1934, -1, S[both])
    D = {k:depth(v,n) for k,v in F.items()}
    for j in range((n+1)//2,n):
        V, offsets, variable = {}, {}, []
        for d,i in D.items():
            if i <= j:
                V[d] = space(F[d],j)
                offsets[d] = 0
                continue
            t = F[d][::3**(n-i)].reshape(-1,3)
            assert np.all(t.sum(1)%3 == 0)
            a = (t[:,1]-t[:,0])%3
            assert (a != 0).all()
            rows = a.reshape(3**j,-1)
            assert np.all(rows==rows[:,:1])
            if len(np.unique(a)) > 1:
                variable.append(d)
            V[d] = space(a,j)
            offsets[d] = 3**(i-j-1)
        if j == (n+1)//2 and n >= 5:
            v = np.isin(S, variable).any(1)
            opt = (ranks==ranks.min(axis=0)).all(1)
            if n==6:
                special = np.isin(S,[1441,1928,2090]).sum(1)==3
                assert special.sum()==23
                for d in (1441,1928,2090):
                    t=F[d][::3**(n-D[d])].reshape(-1,3)
                    x=np.arange(len(t))//(len(t)//3)
                    assert np.all((t[:,1]-t[:,0])%3==(2-x*x)%3)
                assert np.array_equal(opt, (~v)|special)
            else:
                assert np.array_equal(opt, ~v)
            print('n',n,'variable slopes above cut',j,variable)
        # Equal spaces of low columns or slopes need only one representative.
        ids, generators = {}, []
        for d,b in V.items():
            gen = tuple(b.values())
            if gen not in generators:
                generators.append(gen)
            ids[d] = generators.index(gen)
        @lru_cache(maxsize=65536)
        def basis(seq):
            if not seq:
                return {}
            b = basis(seq[:-1]).copy()
            for pair in generators[seq[-1]]:
                insert(b,*pair)
            return b
        hist = Counter()
        for row, actual in zip(S.tolist(),ranks[:,j-1].tolist()):
            seq = tuple(ids[d] for d in row)
            bound = len(basis(seq)) + sum(offsets[d] for d in row)
            assert actual <= bound
            hist[(bound,actual)] += 1
        basis.cache_clear()
        print(n, j, 'bound,rank,count', sorted((p,r,c) for (p,r),c in hist.items()), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--digits', nargs='+', type=int, default=[3,4,5,6,7], choices=range(3,8))
    p.add_argument('--results',type=Path,default=Path('results'))
    args=p.parse_args()
    for n in args.digits:
        analyze(n,args.results,responses(n))
