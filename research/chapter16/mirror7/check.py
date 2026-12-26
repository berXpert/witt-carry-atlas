from gen import build,subprocess
from tempfile import TemporaryDirectory
import sys
from collections import Counter
from pathlib import Path
def load(n):
 return [tuple(map(int,l.split())) for l in open(Path(sys.argv[1])/f'atlas{n}')]
A={n:load(n) for n in range(1,13)}
def words(n):
 for i,(m,e,p,q) in enumerate(A[n]):
    if i%3 and e==2*m:
        b=1 if p>q else 2
        yield i,m,b,max(p,q)
def w(n,i):return ''.join(str(i//3**j%3)for j in reversed(range(n)))
def W(n,i,j):
 r=10**10
 while n:
    k=(9,21,27)[j%3]*9**(j//3) if i%3 else 3**(j+1)
    i//=3;n-=1;j+=1
    r=min(r,(A[n][i][0] if n else 1)*k)
 return min(r,(9,21,27)[j%3]*9**(j//3),3**(j+1))

T=[(i,m,b,r)for i,m,b,r in words(11) if r<3*m and W(11,i,0)<=2*m+r]


def scan(tmp):
    build(Path(__file__).resolve().parents[1]/'ancestry/scan.cpp',tmp)
    s=(tmp/"sample.cpp").read_text().replace('i<=n+5','i<=n+4').replace('auto g=child(child(child(z,b),b),0);','').replace('q=ord(g[0])','q=1').replace('for(cap=256','for(cap=640')
    (tmp/"low.cpp").write_text(s)
    subprocess.run(['g++','-O3','-fopenmp',str(tmp/'low.cpp'),'-lgmpxx','-lgmp','-o',str(tmp/'low')],check=True)
    def collect(binary,n,cases):
        inputs=''.join(f'{i} {b}\n' for i,m,b,r in cases)
        data=subprocess.check_output([str(tmp/binary),str(n)],input=inputs,text=True)
        return iter(tuple(map(int,row.split()))[:2] for row in data.splitlines())
    return {**{n:collect('sample',n,[x for x in words(n) if x[3]>=3*x[1]]) for n in range(9,12)},
            'low':collect('low',11,T)}


def mate(s):
    if len(s)<3 or s[-2]!='0':
        return s
    u=s[:-2]
    a,e,p,q=A[len(u)][int(u,3)]
    if p==q:
        return s
    v=mate(u)
    _,_,P,Q=A[len(v)][int(v,3)]
    fast='2' if p>q else '1'
    delayed='1' if P>Q else '2'
    ans=v+'0'+(delayed if s[-1]==fast else str(3-int(delayed)))
    return ans


def run(data):
    neg=str.maketrans('12','21')
    print('length ties short outside parents last-size-fail negation-size-fail masks')
    previous={}
    for n in range(1,12):
        V={}
        for i,m,b,r in words(n):
            s=w(n,i)
            if n<=8:
                f,g=A[n+3][27*i+4*(3-b)][0],A[n+4][81*i+12*b][0]
            elif r>=3*m:
                f,g=next(data[n])
            else:
                assert W(n,i,0)>4*m and W(n,i,1)>=8*m and W(n,i,2)>=12*m
                if n<11:
                    f=A[n+2][9*i+(3-b)][1+(3-b)]
                elif W(n,i,0)>2*m+r:
                    f=4*m+r
                else:
                    f=next(data['low'])[0]
                assert f<7*m
                g=f
            V[s]=f-7*m,g-7*m
            assert (min(V[s])==0 if r>=3*m else f==g<7*m)
        masks=Counter()
        short=outside=bad=negfail=0
        for s,pair in V.items():
            v=mate(s)
            assert mate(v)==s and V[v]==pair[::-1]
            assert A[n][int(s,3)][0]==A[n][int(v,3)][0]
            if max(pair)<=0:
                assert v==s
                short+=min(pair)<0
                outside+=min(pair)==0
                continue
            t=s
            while len(t)>=3 and t[-2]=='0' and t[:-2] in previous:
                t=t[:-2]
            flips=tuple(i+1 for i,(a,b) in enumerate(zip(s,v)) if a!=b)
            assert flips==tuple(range(len(t)+2,n+1,4))
            masks[flips]+=1
            u=s[:-2]
            m,e,p,q=A[n-2][int(u,3)]
            x,y=previous[u]
            assert pair==((x+m,0) if s[-1]==('2' if p>q else '1') else (0,y+m))
            last=s[:-1]+s[-1].translate(neg)
            assert V[last][0]*pair[0]==V[last][1]*pair[1]==0
            bad+=V[last]!=pair[::-1]
            z=V[s.translate(neg)]
            assert (z[0]>0)==(pair[0]>0) and (z[1]>0)==(pair[1]>0)
            negfail+=V.get(s.translate(neg))!=pair
        assert sum(masks.values())==2*sum(len(s)==n-2 for s in previous)
        previous.update(V)
        print(n,len(V),short,outside,sum(masks.values())//2,bad,negfail,sorted(masks.items()))
    for it in data.values():
        assert next(it,None) is None


if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        run(scan(Path(tmp)))
