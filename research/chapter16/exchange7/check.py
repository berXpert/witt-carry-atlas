"""Recompute the exchanged coefficients from integer ghosts on selected paths."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

source = Path(__file__).resolve().parents[1] / 'ancestry' / 'scan.cpp'
limit = int(sys.argv[2]) if len(sys.argv)>2 else 6


def build(tmp):
    src = source.read_text()
    src = src[:src.index('    const P& a=s[0]')] + """
    cout<<w<<" ";
    for(auto c:s[0]) cout<<char('0'+c%3);
    cout<<'\\n';
    out[w].d=1;
}
""" + src[src.index('int main('):]
    src = src.replace('for(cap=128;', '''int precision, id;
    cin>>precision;
    for(auto& r:out) r.d=-1;
    while(cin>>id) out[id].d=0;
    for(cap=precision;''').replace('for(auto r:out)', 'if(false) for(auto r:out)')
    (tmp/'coeff.cpp').write_text(src)
    subprocess.run(['g++','-std=c++17','-O3',str(tmp/'coeff.cpp'),'-lgmpxx',
                    '-lgmp','-o',str(tmp/'coeff')],check=True)


def evaluate(n, tasks):
    query = ' '.join(map(str, [1+max(tasks.values()), *tasks]))
    out = subprocess.check_output([str(tmp/'coeff'),str(n)], input=query.encode())
    rows = {int(idx):line for idx,line in map(bytes.split,out.splitlines())}
    assert rows.keys() == tasks.keys()
    return rows


def window(n,i,j):
    def T(k):
        return (9,21,27)[k%3]*9**(k//3)
    if not n:
        return min(T(j),3**(j+1))
    digit = i%3
    cost = T(j) if digit else 3**(j+1)
    return min(window(n-1,i//3,j+1),cost*depth[n-1,i//3])


depth = {(0,0):1}
with TemporaryDirectory() as work:
    tmp = Path(work)
    build(tmp)
    print('u_length  u_ties  exchanged_stems  larger_depths_differ')
    for n in range(1,limit+1):
        jobs = []
        for i,row in enumerate((Path(sys.argv[1])/f'atlas{n}').read_text().splitlines()):
            r,h,p,q = map(int,row.split())
            depth[n,i] = r
            if i%3 and h==2*r:
                assert all(window(n,i,j)>r*k for j,k in enumerate((4,6,10,14,18)))
                for b in (1,2):
                    s = 9*i+b
                    jobs.append((r, 1 if p>q else 2, b, 27*s+4*(3-b), 81*s+12*b))
        F = evaluate(n+5,{f:14*r for r,_,_,f,_ in jobs})
        G = evaluate(n+6,{g:14*r for r,_,_,_,g in jobs})
        unequal = 0
        for r,beta,b,f,g in jobs:
            k = 14*r
            assert F[f][:k] == G[g][:k] == b'0'*k
            assert F[f][k]-48 == (-beta-b)%3
            assert G[g][k]-48 == (b-beta)%3
        if n<=6:
            d = [int(row.split()[0]) for row in (Path(sys.argv[1])/f'atlas{n+5}').read_text().splitlines()]
            e = [int(row.split()[0]) for row in (Path(sys.argv[1])/f'atlas{n+6}').read_text().splitlines()]
            for r,beta,b,f,g in jobs:
                if b==beta:
                    fast = 27*(g//81 + 3-2*b)+4*b
                    assert min(d[fast],e[g])>14*r
                    unequal += d[fast]!=e[g]
        print(n,len(jobs)//2,len(jobs),unequal if n<=6 else '-')
