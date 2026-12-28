"""Exhibit a mixed member and an outsider with identical full parents."""
from recognition import histories, best, direct
from prefix import mixed, step, lines


def collision(s, e, y):
    target = mixed(s)[0]
    i = next(i for i,t in enumerate(lines) if t.startswith(str(s)+'110000 '))
    parents = {mixed(s)[1][:81]+bytes(map(int,t))
               for row in lines[i+1:i+3] for t in row.split()[2:]}
    assert len(parents)==12
    def visit(a,b,h,path):
        if h==14:
            if a[:126] != target[:126]:
                return
            for goal in sorted(parents):
                if b[:96] != goal[:96]:
                    continue
                x,v = a,b
                seq = path
                for k in range(14,26):
                    choices = [step(v,324,k,c) for c in range(3)]
                    assert {z[82+k] for z in choices}=={0,1,2}
                    c = next(c for c,z in enumerate(choices) if z[82+k]==goal[82+k])
                    v = choices[c]
                    x = step(x,1134,k,c)
                    seq += (c,)
                assert v==goal and x[:126]==target[:126] and x[126]!=target[126]
                assert direct(e,seq)==x
                yield seq
            return
        for c in range(3):
            x = step(a,1134,h,c)
            if x[:min(126,84+3*(h+1))]!=target[:min(126,84+3*(h+1))]:
                continue
            yield from visit(x,step(b,324,h,c),h+1,path+(c,))
    from stabilizer import neg
    assert best(e,target)[0]==154
    return next(seq for sign,a,b in [(1,e,y),(2,neg(e),neg(y))]
                for seq in visit(a,b,1,(sign,)))


if __name__=='__main__':
    wanted={'21221111222','12112222111'}
    for s,e,y,p,t in histories():
        for w in p:
            if w+t in wanted:
                print(s,w+t,collision(s,e,y))
                wanted.remove(w+t)
        if not wanted:
            break
    assert not wanted
