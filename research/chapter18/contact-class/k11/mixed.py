"""Mixed anchors built from the K10 blocks in application order."""
import sys
sys.path[:0]=['k10','k8']
from rotation import blocks,power,units,update


def rotate(b,m,t,extra,h):
    n=power(m)
    assert t>0 and units(t)==[t] and 0<=h<n
    i=(3*t-1)//2
    w='U'*t
    for j in extra:
        assert j>0 and units(j)==[j]
        a=power((i+j)//i)
        c=power((i+j)//j)
        w=w+'V'*j+w*(a-1)+'V'*(j*(c-1))
        i+=j
    assert i<m
    u,v=blocks(b)
    for letter in 'V'*h+w+'V'*(n-h+(-len(w))%n):
        yield from u if letter=='U' else v


def check():
    for t,extra in [(1,[1]),(3,[3]),(3,[3,1]),(1,[9,1])]:
        i=(3*t-1)//2+sum(extra)
        m=i+3
        for b in (1,2):
            for c in (0,b):
                seen=[]
                y=(c,)+tuple(j%3 for j in range(m))
                for h in range(4):
                    a=y
                    w=list(rotate(b,m,t,extra,h))
                    for p,q in w:
                        a=update(a,p,q)
                    if not c:
                        assert a==y
                    else:
                        for k,z in enumerate(seen):
                            d=i+units(h-k)[0]
                            assert a[:d]==z[:d] and a[d]!=z[d]
                        seen.append(a)
        print('anchor',i,'width',m,'pairs',len(w))


if __name__=='__main__':
    check()
