"""Label and orientation quotients after tangent normalization."""
import sys
from collections import defaultdict,Counter
sys.path.insert(0,'../contact44')
from scan import canonical,read,jets


def reverse(u):
    k,e,Q=u
    return canonical(k,{0:e*(-1)**(k%2)%3},{i:c*(-1)**(i%2)%3 for i,c in Q})


def main():
    rows={}
    for prefix,b,X,U,Y in read(sys.argv[1]):
        a=next(i for i,v in enumerate(X) if i%3 and v)
        rows.setdefault((b,X[:a+100],U[:144],Y),prefix)
    assert len(rows)==3008
    classes={}
    for i,((b,X,U,Y),w) in enumerate(rows.items()):
        for j in [1,2]:
            u=canonical(*jets(X,U,Y,b,j))
            v=classes.setdefault((b,u),(-b*j%3,w))
            assert v[0]==-b*j%3
        if '--representatives' in sys.argv and len(classes)==72:break
        if i%500==0:print(i,len(classes),file=sys.stderr,flush=True)
    assert len(classes)==72
    rev={u:reverse(u) for b,u in classes}
    assert all(reverse(r)==u for u,r in rev.items())
    for labels,both in [(True,False),(False,False),(True,True),(False,True)]:
        groups=defaultdict(list)
        for (b,u),(c,w) in classes.items():
            key=b if labels else None,min(u,rev[u]) if both else u
            groups[key].append((b,c,w))
        print(labels,both,len(groups),sorted(Counter(len(g) for g in groups.values()).items()))
        mixed=[g for g in groups.values() if len({b for b,c,w in g})>1]
        bad=[g for g in groups.values() if len({c for b,c,w in g})>1]
        print('sign ambiguity',len(mixed),mixed[:1])
        print('trit ambiguity',len(bad),bad[:1])

if __name__=='__main__':main()
