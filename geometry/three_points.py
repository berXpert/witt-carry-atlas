"""Check the proposed three-point laws. Run next to the compiled driver."""
import argparse
from itertools import product
from subprocess import check_output

def translate(a):
    """Compute f(1+s) over F3. Group powers by exponent modulo three."""
    if len(a)==1:
        return a
    n=(len(a)+2)//3
    a=a+[0]*(3*n-len(a))
    x,y,z=(translate(a[i::3]) for i in range(3))
    b=[0]*len(a)
    for i in range(n):
        b[3*i]=(x[i]+y[i]+z[i])%3
        b[3*i+1]=(y[i]+2*z[i])%3
        b[3*i+2]=z[i]
    return b

def run(jobs):
    text=''.join(f"{w or '-'} {cap}\n" for w,cap in jobs)
    out=check_output([args.driver],text=True,input=text).splitlines()
    assert len(out)==len(jobs)
    for (w,n),line in zip(jobs,out):
        a,b,x,y=(list(map(int,v)) for v in line.split())
        assert all(len(p)==n+1 for p in (a,b,x,y))
        assert not any(x[1::2]) and not any(y[1::2])
        active=int(not w.strip('1'))
        assert (x[0],y[0])==(active,(-active)%3)
        yield w,a,b,x,y

def lead(p):
    return next((i,c) for i,c in enumerate(p) if c)

def full():
    jobs=[(''.join(d),3**(n+2)-1) for n in range(6) for d in product('012',repeat=n)]
    for w,a,b,x,y in run(jobs):
        assert translate(a)==x and translate(b)==y
        assert a[0]==b[0]==0
        assert a[3**(len(w)+1)-1]==b[-1]==2
        # Recenter at -1. From t=1+s to t=-1+h use s=1+h.
        for orig,shifted in [(a,x),(b,y)]:
            assert translate(shifted)==[c*(-1)**(i%2)%3 for i,c in enumerate(orig)]
    print(len(jobs),'complete A,B pairs through interior length 5: all three points agree.')

def long_words():
    # A leading 2 requires modular reduction inside constant cubing.
    # Both formerly failed exact division before returning these rows.
    for w,a,b,x,y in run([('2'+'0'*27,64),('1120'*7,64)]):
        assert not any(b) and not any(y)
        if w[0]=='2':
            assert lead(a)==(2,1) and lead(x)==(2,2)
        else:
            assert not any(a) and not any(x)

def tower():
    print('k  word                 d0    e0    d1    e1   d1/2   ord1(B-A^3)  sign')
    for k in range(args.max_k+1):
        q=3**k
        cap=min(10*q,65535)
        jobs=[('1'*(2*k)+'2',cap),('1'*(2*k),2*q),('1'*(2*k+1),4*q)]
        (w,a,b,x,y),(_,_,_,odd,_),(_,_,_,even,_)=list(run(jobs))
        assert lead(a)==(2*q,1 if k==0 else 2)
        assert not any(b[:4*q]) and b[4*q]==((1-k) if k else -1)%3
        assert lead(x)==(2*q,2) and lead(y)==(6*q,2)
        assert not any(odd[1:2*q]) and odd[2*q]==2
        assert not any(even[1:4*q]) and even[4*q]==(k+2)%3
        e0=next((i for i,c in enumerate(b) if c),f'>{6*q}')
        delta=y.copy()
        for i in range(cap//3+1):
            delta[3*i]=(delta[3*i]-x[i])%3
        assert not any(delta[:8*q]) and delta[8*q]==(-k-1)%3
        order,sign=lead(delta)
        if k%3==2:
            # Finite regression only. The deeper excess has no general proof.
            assert (order,sign)==(9*q+3**((k+4)//3),1)
        print(f'{k}  {w:18} {lead(a)[0]:5} {str(e0):>5} {lead(x)[0]:5} {lead(y)[0]:5} {lead(x)[0]//2:6} {order:13} {1 if sign==1 else -1:5}')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--driver',default='./points')
    ap.add_argument('--max-k',type=int,choices=range(9),default=8)
    args=ap.parse_args()
    full()
    long_words()
    tower()
