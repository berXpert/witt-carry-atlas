"""Add an earlier scale, conditioning on each resulting prefix."""
from bands import *

extra=rotations(27)
print('extra pairs',2*len(extra[0][0]))
for l,letters,v,u in [(1,'SSHHKH',(1,0),(1,2)),(2,'SSSSHK',(0,0),(2,0))]:
    pre=prefix_table(data,l)[0,v,u]+expand(l,0,''.join(primitives[c,1] for c in letters))
    Z,mid=old['from_seed'](l,m,pre)
    def contributions(Ms,X):
        base=project(X)
        out={}
        for h,A in enumerate(Ms):
            AX=apply(A,X)
            for j,B in enumerate(Ms):
                out[diff(project(apply(B,AX)),base)]=(h,j)
        return out
    low={x[:4] for x in contributions(bands[0][1],Z)}
    print('sign',l,'first two originally',len(low))
    final={}
    # 27+81 > 91 makes the last term independent of this extra pair.
    last=contributions(bands[2][1],Z)
    for t in range(81):
        h,j=divmod(t,9)
        X=apply(extra[1][j],apply(extra[1][h],Z))
        image={project(X):(h,j)}
        for choices in (contributions(bands[0][1],X),contributions(bands[1][1],X),last):
            image={add(a,b):x+y for a,x in image.items() for b,y in choices.items()}
        final.update(image)
        if len(final)==3**8:break
    print('sign',l,'tries',t+1,'image',len(final))
    target=tuple((l+i)%3 for i in range(8))
    params=final.get(target,next(iter(final.values())))
    raw=''.join(([extra]+bands)[i//2][0][p] for i,p in enumerate(params))
    word=pre+expand(l,0,raw)
    J,mid=old['from_seed'](l,m,word)
    if len(final)==3**8:assert project(J)==target
    assert project(J)==project(apply(matrix(raw,m),Z))
    assert tuple(row[:2] for row in J)==tuple(row[:2] for row in Z)
    Z0,M0=old['from_seed'](l,m,pre[:2])
    assert action(l,Z0[1][0],M0,data[l,pre[:2]],word[2:])==(0,v,u)
    print('sign',l,'params',*params,'result',*project(J),'length',len(word))
