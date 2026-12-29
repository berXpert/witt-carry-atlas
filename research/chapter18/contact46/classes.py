from collections import defaultdict,Counter
import sys
sys.path.insert(0,'../contact45')
from labels import canonical,reverse,read,jets


def classes(path):
    D=set()
    keys={}
    for prefix,b,X,U,Y in read(path):
        a=next(i for i,v in enumerate(X) if i%3 and v)
        raw=b,X[:a+100],U[:144],Y
        if raw in D:continue
        D.add(raw)
        for j in [1,2]:
            u=canonical(*jets(X,U,Y,b,j))
            keys.setdefault((b,u),(j,prefix))
        if len(keys)==72:break
    assert len(keys)==72
    groups=defaultdict(dict)
    for (b,u),v in keys.items():
        key=min(u,reverse(u))
        assert b not in groups[key]
        groups[key][b]=v
    assert Counter(map(len,groups.values()))=={1:8,2:32}
    return groups


def predict(k,R):
    if k==14092:return R[11178]
    if k==14087 and R.get(11124)==2:
        return 1 if R.get(11178)==1 else 2
    return 0


if __name__=='__main__':
    groups=classes(sys.argv[1])
    for (k,e,R),D in sorted(groups.items()):
        r=dict(R)
        b=predict(k,r)
        assert (set(D)=={b} if b else set(D)=={1,2})
        print(k,e,r.get(11124,0),r.get(11178,0),b,
              *(f'{p}:{j}:{w}' for p,(j,w) in sorted(D.items())))
