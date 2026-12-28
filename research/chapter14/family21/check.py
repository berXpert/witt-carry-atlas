"""Count rational arcs using exact residues, including wraparound."""
from ast import literal_eval
from collections import defaultdict
from math import gcd
from pathlib import Path
from sys import argv

if not __debug__:
    raise RuntimeError("assertions required")


def form(x, y, side):
    if side == 1:
        return 27*x**8-18*x**4*y**4+24*x*x*y**6-y**8
    return 243*x**8-648*x**6*y*y+54*x**4*y**4-y**8


def nearby(roots, b, scale):
    # Bin b*theta modulo one. Adjacent bins suffice at distance 14*b/scale.
    size = scale // (14*b)
    assert size > 2
    bins = defaultdict(list)
    for p,r in roots:
        index = (b*r % (p*p))*size // (p*p)
        for key in (index-1,index,index+1):
            for q,s in bins.get(key % size, ()):
                if p == q:
                    continue
                N = p*q
                num = b*(r*q*q-s*p*p)
                a = (num + N*N//2)//(N*N)
                h = num-a*N*N
                if gcd(a,b) != 1 or abs(h)*scale > 14*b*N*N:
                    continue
                assert h and gcd(h,b*N) == 1
                yield p,q,h
        bins[index].append((p,r))


data = [literal_eval(line) for line in open(argv[1])]
old = Path(__file__).resolve().parents[1]/"family20"/"replay.txt"
counts = {(x,i):c for x,t,i,r,a,c,w in
          (map(int,line.split()) for line in old.read_text().splitlines()[1:9])}
print("X side B inner outer short_gap reconstructed_C")
for X in (8,16,32,64):
    T, = {t for x,t,*_ in data if x == X}
    for side in (1,2):
        roots = [(row[2],row[side+2]) for row in data if row[0] == X]
        bins = {1 << j:[0]*4 for j in range((2*X).bit_length())}
        for b in range(1,2*X+1):
            stats = bins[1 << (b.bit_length()-1)]
            for p,q,h in nearby(roots,b,T*T):
                N = p*q
                gap = abs(p-q)
                y = b*gap**2
                assert form(h,y,side) % N == 0
                assert form(h,y+2*b*N,side) % (N*N) == 0
                assert max(abs(h),y)**8 * 1000 >= N
                stats[0] += 2*(abs(h)*T*T <= 7*b*N*N)
                stats[1] += 2
                stats[2] += 2*(gap <= X)
                top = min(2*X//b,14*X*N*N//(abs(h)*T*T))
                stats[3] += 2*max(0,top-X//b)
        C = sum(z[3] for z in bins.values())
        assert C == counts[X,side]
        assert sum(X*z[0]//(4*B) for B,z in bins.items()) <= C
        assert C <= sum(2*X*z[1]//B for B,z in bins.items())
        for B,z in bins.items():
            print(X,side,B,*z)
