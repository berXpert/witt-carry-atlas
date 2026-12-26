"""Check the high-side test using only the stem and immediate child."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

source = Path(__file__).resolve().parents[1] / 'ancestry' / 'scan.cpp'
limit = int(sys.argv[2]) if len(sys.argv)>2 else 11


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
from math import comb
from fractions import Fraction


def scalar(i,k):
    return Fraction(comb(3**(i+1),k),3**(i+1))-Fraction(comb(3**i,k),3**i)


for k in range(1,36):
    v = scalar(4,k)-(scalar(2,k//3) if k%3==0 else 0)
    assert v.denominator%3 != 0 and (v.numerator+int(k==27)*v.denominator)%3==0


def packed(row, offset, length):
    return sum((c-48)<<(40*j) for j,c in enumerate(row[offset:offset+length]))


with TemporaryDirectory() as work:
    tmp = Path(work)
    build(tmp)
    print('n ordinary short resonant lead_matches reach_5m')
    for n in range(1,limit+1):
        ordinary = short = match = survive = 0
        jobs = []
        for i,row in enumerate((Path(sys.argv[1])/f'atlas{n}').read_text().splitlines()):
            m,h,p,q = map(int,row.split())
            depth[n,i] = m
            if n<3 or not (i%3 and i//3%3 and h==2*m):
                continue
            assert m==3*depth[n-2,i//9]
            if i//9%3==0 or i//27%3:
                assert window(n,i,0)>=6*m and max(p,q)<3*m
                ordinary+=1
                continue
            assert 2*window(n,i,0)==9*m and m==6*depth[n-3,i//27]
            short+=1
            if 2*max(p,q)==5*m:
                jobs.append((i,3*i+(1 if p>q else 2),m))
        if jobs:
            X=evaluate(n-3,{i//27:5*m//27+1 for i,e,m in jobs}) if n>3 else {0:b"022"}
            S=evaluate(n,{i:2*m for i,e,m in jobs})
            E=evaluate(n+1,{e:3*m for i,e,m in jobs})
            for i,e,m in jobs:
                L=m//2+1
                product=packed(S[i],m,L)**2*packed(E[e],5*m//2,L)
                for j in range(L):
                    value=(product>>(40*j))%2**40
                    if j%27==0:
                        value-=X[i//27][m//6+j//27]-48
                    if value%3:
                        break
                if j>0:
                    match+=1
                if j==L-1:
                    survive+=1
                assert j<L-1
        print(n,ordinary,short,len(jobs),match,survive,flush=True)
