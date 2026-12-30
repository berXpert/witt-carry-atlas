"""Extend a seed by matching one projected input. Recheck by Horner composition."""
import sys
from subprocess import check_output
sys.path[:0] = ['../../review', '../../../contact40']
from sweep import step, flip
from audit import graph, compose, val

def read(w):
    b,a,_,p,_ = map(int,w[-5:])
    x,s = 3-b,(b-a-p)%3
    assert s
    requests = [w+' 971']+[f'{w}{3-s}{j} 2915' for j in (1,2)]
    parent,*children = check_output([sys.argv[1]], input='\n'.join(requests)+'\n',text=True).splitlines()
    hits=[]
    for child in children:
        H = graph(child,972,x,3-s)[0]
        i=val(H)
        hits.append((6804+i,H[i]))
    print(w,x,s,*hits)
    return (x,s),hits,graph(parent,324,x,s)

def project(X,d):
    return bytes(c if (d+i)%3 else 0 for i,c in enumerate(X))

def verify(w,z,k,seed,base,negative):
    labels,first,src=read(w)
    signs,last,tgt=read(z)
    assert labels==signs and [h for h,c in first]!=[h for h,c in last]
    assert all(val(project(a,0))==k for a in src+tgt)
    n=324-k
    deg=[2268+k,648+k,324+k]
    goal=[project(flip(a[k:],d) if negative else a[k:],d) for a,d in zip(tgt,deg)]
    d=deg[base]
    X=project(src[base][k:],d)
    U=bytes([1])+bytes(n-1)
    for i in range(1,n):
        a=int(seed[i-1]) if i<=len(seed) else (goal[base][i]-X[i])*X[0]*d%3
        X=step(X,d,i,a)
        U=step(U,1,i,a,False)
    assert X==goal[base]
    lengths=[]
    for row,d,G in zip(src,deg,goal):
        Y=project(compose(row[k:],d,U),d)
        lengths.append(k+next((i for i in range(n) if Y[i]!=G[i]),n))
    print('target sign',-1 if negative else 1,'unit',''.join(map(str,U)))
    print('exclusive cuts H E A',*lengths)
    return lengths

assert verify('0011212012211','00022121012212',188,'1122001200122112221',1,True)==[296,324,324]
assert verify('000012211012212','000000021122012211',191,'1120111021001100020',1,True)==[324,324,299]
for base,lengths in [(0,[324,302,299]),(2,[299,299,324])]:
    assert verify('11111012211','11111012212',191,'',base,False)==lengths
