"""C14.194: first and second moments, exact count fibers, archived rows."""
from collections import defaultdict
from csv import DictReader
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")


def moments(hist):
    return tuple(sum(n*i**d for i,n in enumerate(hist)) for d in range(3))


def bounds(M,N,S,T):
    real_lo = max(0, N-Q((M+1)*S-T,M))
    real_hi = min(N+Q(T-(2*j+1)*S,j*(j+1)) for j in range(1,M))
    assert (T-S)%2==0
    D = (T-S)//2
    A = N-S+D
    J = D//3
    if M==3:
        lo = max(0,A-J)
    else:
        assert M==4
        lo = max(0,A-(3*J)//2)
    hi = real_hi.numerator//real_hi.denominator
    assert real_lo<=lo<=hi<=real_hi
    return real_lo,real_hi,lo,hi


def histograms(slots,budget):
    if slots==0:
        yield ()
    else:
        for n in range(budget+1):
            for rest in histograms(slots-1,budget-n):
                yield (n,)+rest


def synthetic(M):
    fibers = defaultdict(set)
    count = 0
    for hist in histograms(M+1,16):
        fibers[moments(hist)].add(hist[0])
        count += 1
    extra = 0
    for data,values in fibers.items():
        L,H,lo,hi = bounds(M,*data)
        assert values==set(range(lo,hi+1))
        extra += L==0 and lo>0
    print("M",M,"histograms",count,"fibers",len(fibers),
          "integer-only witnesses",extra)


def parity():
    for r in range(2,12):
        k = r-2
        for B in range(int(k>=2)+1):
            factor = 1+(-1)**k
            assert factor*(4-k)*(6-k)*(8-k)*B==96*B*(k==2)
            assert factor*(2-k)*(4-k)*(6-k)*(8-k)==768*(k==0)
            assert factor*(6-r)*(10-r)*B==24*B*(r==4)-8*B*(r==8)
            assert factor*(4-r)*(10-r)*(1-B)==32*(r==2)-16*(1-B)*(r in (6,8))
    # Identical first two moments despite a single opposite outcome.
    assert moments((1,0,3,0))==moments((0,3,0,1))
    assert bounds(4,*moments((1,0,2,0,0)))[:3]==(0,1,1)
    assert moments((1,0,2,0,0))==moments((0,Q(8,3),0,0,Q(1,3)))
    # x=0,3 passes the quadratic test even though the first fails.
    assert bounds(3,2,3,9)==(1,1,1,1)


def archive(name):
    # B is equivalent to positive rank before the two section deletions.
    hist = [[0]*5,[0]*4]
    counts = [0,0]
    odd = 0
    with (Path(__file__).resolve().parents[1]/"family28"/name).open() as file:
        for row in DictReader(file):
            if row["adaptive"]!="1":
                continue
            r = int(row["tailA"])+int(row["tailB"])
            rank = int(row["tail_rank"])
            assert 2<=r<=11 and rank%2==0 and r-2-rank==int(row["nullity"])
            if r%2:
                odd += 1
                continue
            B = int(rank>0)
            x = (r-2)//2-B
            assert x>=0
            hist[B][x] += 1
            if r in (2,4) and rank==r-2:
                counts[B] += 1
    print(name,"odd excluded",odd)
    for b,h in enumerate(hist):
        data = moments(h)
        L,H,lo,hi = bounds(4-b,*data)
        assert lo<=counts[b]==h[0]<=hi
        print("B",b,"hist",*h,"N S T",*data,"real",L,H,
              "integer",lo,hi,"actual",counts[b])


if __name__=="__main__":
    parity()
    for M in (3,4):
        synthetic(M)
    for name in ("detail.csv","extra-detail.csv"):
        archive(name)
