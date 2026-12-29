"""Positive block checks and deterministic shift selection."""
from itertools import product, combinations
import sys
sys.path.insert(0,'../mid41')
from interval import matrix,recursive,diff

I=(1,0,0,1)
Z=(0,0,0,0)
H,K=(1,0,0,2),(0,2,1,0)
def jet(w):
    return [tuple(t%3 for t in x) for x in matrix(w,26)]
def project(J):
    # Divide by the top-left entry, starting at 1.
    out=[]
    for i,A in enumerate(J):
        out.append(tuple((a-sum(J[j][0]*out[i-j][t] for j in range(1,i+1)))%3
                         for t,a in enumerate(A)))
    return out
def times(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return ((a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3)
def cube_pulse(t,k):
    q=k//3
    # K cubed is -K.
    return recursive.pulse(t,q,1 if t=='H' else 2)*3

def cuts():
    words=[''.join(recursive.pulse(t,1) for t in w) for w in product('HK',repeat=4)]
    prefixes=[project(jet(w)) for w in words]
    assert all(jet(w*27)==[I]+[Z]*26 for w in words)
    pairs={}
    for i,j in combinations(range(16),2):
        d=next(s for s in range(1,15) if prefixes[i][s]!=prefixes[j][s])
        pairs[i,j]=d,diff(prefixes[i][d],prefixes[j][d])
    print('prefix pairs',len(pairs),'latest split',max(d for d,D in pairs.values()))
    for k in (3,6,9,12):
        seen=set()
        for t,A in [('H',H),('K',K)]:
            U=cube_pulse(t,k)
            assert jet(U)[:k+1]==[I]+[Z]*(k-1)+[A]
            # Raw strings act left to right, hence the prefix on the left
            # of the matrix product appears at the end of this string.
            readings=[jet(w*26+U+w) for w in words]
            for (i,j),(d,D) in pairs.items():
                B=diff(times(D,A),times(A,D))
                assert readings[i][:d+k]==readings[j][:d+k]
                assert diff(readings[i][d+k],readings[j][d+k])==B
                if B!=Z:seen.add((i,j))
        assert len(seen)==120
        print('anchor',k,'separated',len(seen))

def greedy():
    h=3
    targets=set(range(61,121))
    worst=[]
    for mask in range(1,1024):
        J=[d for d in range(1,11) if mask>>(d-1)&1]
        moves={}
        for s in targets:
            for d in J:
                j=h+(s-d-2)%h
                k=s-d-2-j
                assert 2*h<k<=120 and k%h==0
                moves.setdefault((k,j),set()).add(s)
        assert sum(map(len,moves.values()))==len(J)*len(targets)
        remaining=targets.copy()
        used=0
        while remaining:
            best=max(sorted(moves),key=lambda t:len(moves[t]&remaining))
            hit=moves[best]&remaining
            assert len(hit)*120>=len(J)*len(remaining)
            remaining-=hit
            used+=1
        worst.append(used)
    print('toy sets',len(worst),'max shifts',max(worst),'full set',worst[-1])

cuts()
greedy()
