"""First incompatible common step on the synchronized E and Y pivots."""
from collections import Counter
from groups import generate,groups,last,starts,step


def eligible(e,y):
    return e[78] and y[80] and not any(v for i,v in enumerate(e[:133]) if i%3)


def test(e,y):
    assert eligible(e,y)
    assert all(not c or i in (0,54,72,78) for i,c in enumerate(e[:81]))
    assert all(not c or i in (0,54,72,78,80) for i,c in enumerate(y[:81]))
    results=[]
    for a,b,p in starts(e,y):
        if y[81]==b[81]:continue
        for h in range(1,28):
            j,i=78+3*h,80+h
            if h>=2:
                ce=(e[j]-a[j])*2*e[78]%3
                cy=(y[i]-b[i])*2*y[80]%3
                if ce!=cy:
                    results.append((j-81,'joint',p[0],p[1],ce,cy))
                    break
                a,b=step(a,1134,h,ce),step(b,324,h,cy)
                assert a[j]==e[j] and b[i]==y[i]
            mismatch=next((k for k in range(j,j+3) if a[k]!=e[k]),None)
            if mismatch is not None:
                results.append((mismatch-81,'E',p[0],p[1]))
                break
        else:
            assert b[82:]==y[82:] and a==e
            results.append((81,'survives',p[0],p[1]))
    return results


def census(words):
    amb=list(groups(words))
    assert len(amb)==20
    import joint
    joint.check(words,amb)
    keys=set()
    print('signature zeros short426 long426 E1236 E1239 E1278 short-tests long-tests')
    for sig,e,jets in sorted(amb,key=lambda t:(t[0],len(t[2][0][2]))):
        (lo,y,w),(hi,z,v)=jets
        s=int(sig[0])
        assert (lo,hi)==(72,80) and sig==str(s)+'112200'
        assert w[:-11]==v[:-11] and w[-11:]==('21212122122' if s==1 else '12121211211')
        assert v[-11:]==('21212122222' if s==1 else '12121211111')
        assert y[:102]==z[:102] and (y[102]-z[102])%3==(-s)%3
        target=(2+e[102]+e[144] if s==1 else -e[105]-e[144])%3
        assert z[102]==target
        rows=[]
        for cutoff,u,word in jets:
            keys.add((sig,e,u))
            assert last(e,u,False)==80
            r=test(e,u)
            assert max(t[0] for t in r)==cutoff
            rows.append(' '.join('/'.join(map(str,t)) for t in r))
        print(sig,len(w)-11,y[102],z[102],e[102],e[105],e[144],*rows)
    counts=Counter()
    controls={}
    for (sig,e,y),w in words.items():
        if not eligible(e,y):continue
        r=test(e,y)
        best=max((t[0] for t in r),default=0)
        assert best==last(e,y,True)
        why='+'.join(sorted({t[1] for t in r if t[0]==best})) or 'fixed'
        if (sig,e,y) not in keys:
            controls.setdefault((best,why),(sig,w,r))
        counts['group' if (sig,e,y) in keys else 'control',best,why]+=1
    for key,val in sorted(controls.items()):print('example',*key,*val)
    print('sample last reason count')
    for key,n in sorted(counts.items()):print(*key,n)


if __name__=='__main__':
    census(generate())
