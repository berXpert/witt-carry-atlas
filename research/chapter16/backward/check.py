"""Run with the directory holding atlas1 through atlas12."""
from pathlib import Path
from fractions import Fraction
from collections import Counter
from tempfile import TemporaryDirectory
import subprocess
import sys
from build import run


def word(n,i):
    return ''.join(str(i//3**j%3) for j in reversed(range(n)))


def main(folder,scan):
    A = [[(1,4,0,0)]]
    for n in range(1,13):
        with (folder/f'atlas{n}').open() as f:
            A.append([tuple(map(int,line.split())) for line in f])
        assert len(A[n]) == 3**n

    def W(n,i,j=0):
        r = 10**10
        while n:
            l = (9,21,27)[j%3]*9**(j//3) if i%3 else 3**(j+1)
            i //= 3
            n -= 1
            j += 1
            r = min(r,A[n][i][0]*l)
        return min(r,(9,21,27)[j%3]*9**(j//3),3**(j+1))

    targets = [i for i,(a,b,p,q) in enumerate(A[12]) if a == b]
    with TemporaryDirectory() as tmp:
        run(scan,Path(tmp))
        data = subprocess.check_output([str(Path(tmp)/'zero'),'12'],
                 input=''.join(f'{i}\n' for i in targets).encode()).splitlines()
    Z = dict(zip(targets,(int(line.split()[0]) for line in data),strict=True))
    print('equal parents',len(Z),'largest rise',max(Fraction(d,A[12][i][0]) for i,d in Z.items()))
    actual = set()
    for i,(a,b,p,q) in enumerate(A[12]):
        w = W(12,i)
        low = min(w,3*a,3*b)
        assert Z.get(i,min(a,b)) <= low
        for t,d in enumerate((p,q),1):
            if d > low:
                assert w > 3*a and b > a
                actual.add(i*3+t)

    print('length descents short equal long below above max-ratio stems')
    for n in range(4,14):
        if n < 13:
            observed = {i for i,(d,e,p,q) in enumerate(A[n]) if d>e}
        else:
            observed = actual
        predicted = set()
        counts = Counter()
        ext = {}
        for i,(m,e,p,q) in enumerate(A[n-3]):
            if not i%3 or e!=2*m:
                continue
            t = 2 if p>q else 1
            r = max(p,q)
            k = 27*i+4*t
            predicted.add(k)
            d = A[n-1][9*i+t][t+1]
            assert 6*m < d < 8*m and r < 4*m
            if n<13:
                assert A[n][k][:2] == (d,6*m)
            else:
                assert A[12][9*i+t][0] == 2*m
            counts[(r>3*m)-(r<3*m)] += 1
            counts['below'] += d<4*m+r
            counts['above'] += d>4*m+r
            if r>=3*m:
                assert i%9 in (1,2) and d == 4*m+r
            ext.setdefault(Fraction(d,m),[]).append(word(n-3,i))
        assert predicted==observed
        high = max(ext)
        h = n//2-1
        assert high == 8-Fraction(3,2**h)
        assert sorted(ext[high]) == ['0'*(n%2)+s[:2*h-1] for s in ('1020'*4,'2010'*4)]
        print(n,len(predicted),*(counts[k] for k in (-1,0,1,'below','above')),high,*ext[high])
    for s in ('102','201','0102','0201'):
        i = int(s,3)
        assert W(len(s),i,1)>=32 and W(len(s),i,2)>=48
        assert sorted(A[len(s)][i][2:])==[8,13]


if __name__ == '__main__':
    main(Path(sys.argv[1]),Path(__file__).resolve().parents[1]/'ancestry/scan.cpp')
