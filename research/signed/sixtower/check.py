"""Recompute the signed degrees and test divisibility at a cubic character."""
from pathlib import Path
from subprocess import check_output
from sys import argv, path

here = Path(__file__).resolve().parent
path.insert(0, str(here.parent / "atlas"))
from audit import solve
from symbols import divide, moment

curves = [111673,119323,185353,273547,424099,436073,731971,962393]


def direct(exe,d):
    data = check_output([exe, str(d), "4"], input=" ".join(map(str,solve())),
                        text=True)
    print(d)
    print(data,end="")


def audit(d, rows):
    assert not any(rows[0]) and any(rows[1])
    degrees = {}
    for j,r in enumerate(rows,1):
        assert len(r)==3**j and not sum(r)
        N = 32*d*d
        b = 3**(j+1)
        h, = [i for i in range(3**j) if N*pow(16,i,b)%b in (1,b-1)]
        assert all(r[i] == r[(2*h-i)%len(r)] for i in range(len(r)))
        if j>=3:
            assert all(sum(r[i::3**(j-1)]) == -rows[j-3][i%3**(j-2)]
                       for i in range(3**(j-1)))
        a = [(-1)**(j//2+1)*x for x in r]
        for t in range(j-1,0,-2):
            a = divide(a,t)
        if j>=2:
            degree = next(i for i in range(9) if moment(a,i)%3)
            assert degree == degrees.setdefault(j%2,degree)
        slope=moment(a,1)
        assert slope%3**((j+1)//2)==0
        def pair(values):
            u,v,w = (sum(values[i::3]) for i in range(3))
            return u-w,v-w
        m = 3**(j//2+1)
        if j%2:
            assert pair(a)==(0,0)
            A,B=pair([i*a[i] for i in range(1,len(a))])
            A+=slope
            B+=slope
        else:
            A,B=pair(a)
            A+=slope
            B-=slope
        if j in (4,7):
            print(d, "degrees",degrees[1],degrees[0],"layer",j,
                  "residue mod",m,[A%m,B%m])
    return degrees[1],degrees[0],bool(A%m or B%m)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    if len(argv)>1:
        for d in curves:
            direct(argv[1],d)
    else:
        lines=iter((here/"rows.txt").read_text().splitlines())
        for d in curves:
            assert int(next(lines))==d
            D,count,central=map(int,next(lines).split())
            assert D==(d if d%4==1 else 4*d) and central==0 and count%4==0
            rows=[list(map(int,next(lines).split())) for _ in range(4)]
            if d==731971:
                deep=[list(map(int,s.split())) for s in
                      (here/"layer7.txt").read_text().splitlines()]
                assert deep[:4]==rows and len(deep)==7
                rows=deep
            p,m,out=audit(d,rows)
            assert (p,m)=={119323:(8,4),424099:(8,6)}.get(d,(6,4))
            assert out == (d not in (119323,273547,424099))
        assert next(lines,None) is None
