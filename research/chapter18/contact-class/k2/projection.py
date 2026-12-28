"""Run from contact-class, passing the K1 ghost executable."""
import sys
sys.path.insert(0,'.')
from replay import graph, predict
from functools import lru_cache

if not __debug__:
    raise RuntimeError("enable assertions")
graph = lru_cache(None)(graph)


def visible(f):
    return tuple(sorted((i,v) for i,v in f.items() if i%3))


def depth(w):
    return min(graph(w)[3])


def search():
    v,w = '011111','0011111'
    assert graph(v)[3]==graph(w)[3]
    print("K1",depth(v),depth(w),"11",depth(v+'11'),depth(w+'11'))
    assert depth(v+'11')==depth(w+'11')
    for length in (5,7,9):
        seen = {}
        found = {}
        total = 0
        for p in predict.words(length):
            if not predict.slots(p)[1][0]:
                continue
            for z in range(5):
                v = '0'*z+p
                x,s,E,H,C = graph(v)
                assert H
                total += 1
                a,b = visible(E),visible(H)
                if b==tuple((i+10*3**(length//2),-s*x*c%3) for i,c in a):
                    u = seen.setdefault(('linked',x,s,a[:1]),v)
                    if depth(u)!=depth(v) and 'linked' not in found:
                        found['linked']=(u,v,x,s,depth(u),depth(v),a[:1])
                for mode,key in [('orbit',b[:1]),('H',b),('joint',(a,b)),
                                 ('child',tuple(sorted(H.items())))]:
                    if mode in found or (mode=='child' and length>7):
                        continue
                    u = seen.setdefault((mode,x,s,key),v)
                    if v==u:
                        continue
                    if mode=='child':
                        for digit in '12':
                            pair = str(3-s)+digit
                            if depth(u+pair)!=depth(v+pair):
                                found[mode]=(u,v,pair,depth(u+pair),depth(v+pair))
                                break
                    elif depth(u)!=depth(v):
                        found[mode]=(u,v,x,s,depth(u),depth(v),b[:1])
        print(length,total,found)


if __name__=='__main__':
    search()
