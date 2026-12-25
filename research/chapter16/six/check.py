from pathlib import Path
from runpy import run_path
src=run_path(str(Path(__file__).resolve().parents[1]/'sparse'/'check.py'))
data=src['data']
prepare=src['prepare']
Span=src['Span']
deficit=src['deficit']
red=src['reduce_vec']

def add(v,w):
    a,b=v
    x,y=w
    c,z=~(a|b),~(x|y)
    return (a&z)|(x&c)|(b&y),(b&z)|(y&c)|(a&x)

def closure(group):
    S={(0,0)}
    for v in group:
        S=S|{add(w,v) for w in S}|{add(w,v[::-1]) for w in S}
    return S

def coordinate_chart(bands):
    B=Span()
    for x in bands[1].pivots.values(): B.add(*red(bands[0],*x))
    assert len(B)==3
    mask=sum(1<<i for i in B.pivots)
    return B,mask

def table(T,bands):
    chart,mask=coordinate_chart(bands)
    shifts=sorted(chart.pivots)
    yset={}
    for k,cols in enumerate(T):
        for v in closure(cols[0]):
            a,b=red(chart,*v)
            x,y=v
            t=sum(((x>>s)&1)<<i|((y>>s)&1)<<(i+4) for i,s in enumerate(shifts))
            if (a,b) in yset: assert yset[a,b][0]==t
            yset[a,b]=t,k
    return yset
def print_table(yset):
    for (a,b),(t,k) in yset.items():
        print(*[(a>>(64*i))%(2**64) for i in range(4)],*[(b>>(64*i))%(2**64) for i in range(4)],t,k)

if __name__=='__main__':
    bands,obs=data(6,6561)
    I=prepare(bands,obs,True)
    N=prepare(bands,obs,False)
    schedule=list(range(12,79))+[116,137,1244]
    assert len(schedule)==70 and deficit(N,schedule,3)==0
    hot=table(I,bands)
    num=table(N,bands)
    assert len(num)==39077 and len(hot)==364889
    assert all(hot[x][0]==t for x,(t,k) in num.items())
    first={(a,b):v for (a,b),v in num.items() if a>b}
    print(len(first),len(hot))
    print_table(first)
    print_table(hot)
