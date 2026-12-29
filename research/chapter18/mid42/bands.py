"""Enumerate two independent positive rotations at each of three scales."""
import sys
sys.path.insert(0,'../mid41')
from interval import (matrix,recursive,cores,apply,diff,add,seeds,primitives,
                      prefix_table,old,expand,action)

slots=(46,47,90,91)
m=slots[-1]
data=seeds()
V=primitives['S',1]

def project(Z):
    return tuple(row[j] for j in slots for row in Z)

def rotations(k):
    U=cores(3)[0] if k==40 else recursive.pulse('H',k)
    N=recursive.power(2*k)
    words=[V*(N-h)+U+V*h for h in range(9)]
    matrices=[matrix(w,m) for w in words]
    for h,A in enumerate(matrices):
        for j,B in enumerate(matrices[:h]):
            delta=h-j
            e=3 if delta%3==0 else 1
            assert A[:k+e]==B[:k+e]
            a,b,c,d=diff(A[k+e],B[k+e])
            assert (a*d-b*c)%3
    return words,matrices

ks=(40,54,81)
bands=[rotations(k) for k in ks]
for k,top,(words,_) in zip(ks,(58,85,91),bands):
    assert top<2*k
    assert all(1<s-k-e<=k+4 for s in range(k+5,top+1) for e in (1,3))
    print('anchor',k,'through',top,'pairs',2*len(words[0]))
print('joint',sum(2*len(ws[0]) for ws,_ in bands))
print('separate direct',sum(2*recursive.direct(t,s)[0] for s in slots for t in 'HK'))

for l,letters,v,u in [(1,'SSHHKH',(1,0),(1,2)),(2,'SSSSHK',(0,0),(2,0))]:
    pre=prefix_table(data,l)[0,v,u]+expand(l,0,''.join(primitives[c,1] for c in letters))
    Z,mid=old['from_seed'](l,m,pre)
    assert mid==v and Z[1][0]==0
    base=project(Z)
    image={(0,)*8:()}
    for k,(words,Ms) in zip(ks,bands):
        # Cross terms between distinct anchors vanish (40+54 > 91).
        choices={}
        for h,A in enumerate(Ms):
            AZ=apply(A,Z)
            for j,B in enumerate(Ms):
                choices[diff(project(apply(B,AZ)),base)]=(h,j)
        image={add(p,q):x+y for p,x in image.items() for q,y in choices.items()}
        print('sign',l,'k',k,'choices',len(choices),'image',len(image))
    target=tuple((l+i)%3 for i in range(8))
    params=image.get(diff(target,base),next(iter(image.values())))
    raw=''.join(bands[i//2][0][p] for i,p in enumerate(params))
    word=pre+expand(l,0,raw)
    J,mid=old['from_seed'](l,m,word)
    if len(image)==3**8:assert project(J)==target
    assert project(J)==project(apply(matrix(raw,m),Z))
    assert tuple(row[:2] for row in J)==tuple(row[:2] for row in Z)
    Z0,M0=old['from_seed'](l,m,pre[:2])
    assert action(l,Z0[1][0],M0,data[l,pre[:2]],word[2:])==(0,v,u)
    print('sign',l,'params',*params,'result',*project(J),'length',len(word))
