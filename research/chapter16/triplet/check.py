"""Check the triplet theorem's inputs, then compare with archived delayed orders."""
from fractions import Fraction
from math import comb
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]
seeds = {'12220220':54, '122112220220':486, '12220220220220':972,
         '12221222220220':1458, '12222222220220':1458}


def scalar():
    for a in (0, 1, -1):
        def F(j, i):
            n = 3**j
            return Fraction(comb(n,i)*a**max(n-i,0), n)

        def D(j, i):
            return F(j+1,i)-F(j,i)

        for j in ((0,2) if a else (1,)):
            for i in range(1, 30 if j == 2 else 10):
                c = D(j+2,i) - (D(j,i//3) if i%3 == 0 else 0)
                target = {(0,9):Fraction(-1,3),(1,9):Fraction(1,3),(2,27):-1}
                assert (c-target.get((j,i),0)).numerator%3 == 0


def build(tmp):
    # Expose J by adding the fifth power at v to the appropriate signed child at va.
    source = (root/'horizon/path.cpp').read_text()
    source = source.replace('for(int k=0;k<n;k++){', 'P fifth; for(int k=0;k<n;k++){')
    key = 'assert(ord(a)&&ord(b)&&ord(p)&&ord(q));'
    assert source.count(key) == 1
    source = source.replace(key, '''
        if(k==n-2) fifth=power(a,5,3);
        if(k==n-1){
            auto r=w[k]=='1'?p:q;
            for(int i=1;i<cap;i++)r[i]=(r[i]+fifth[i])%3;
            cout<<"J "<<ord(r)<<endl;
        }
    ''')
    path = Path(tmp)/'path'
    run(['g++','-std=c++17','-O3','-x','c++','-','-lgmp','-o',path],input=source,text=True,check=True)
    return path


def excess(binary, v, d, a):
    text = check_output([binary,v+a,str(6*d)],text=True)
    rows = {w:tuple(map(int,x)) for w,*x in map(str.split,text.splitlines())}
    def W(w,j):
        t = (9,21,27)[j%3]*9**(j//3)
        if not w:
            return min(t,3**(j+1))
        old = rows[w[:-1]][0] if len(w)>1 else 1
        assert old>0
        return min(W(w[:-1],j+1), old*(3**(j+1) if w[-1]=='0' else t))

    u = v[:-1]
    assert v[-1]=='0' and rows[u][:2]==(d,5*d//3) and rows[v][:2]==(d,3*d)
    assert W(u,2)>=10*d and W(v,2)>=18*d and W(v,3)>=30*d and W(v,4)>=48*d
    assert rows[v+a][1+int(a)]==5*d
    delta = rows['J'][0]-5*d
    assert 0 <= 3*delta < 2*d
    return delta


def main():
    scalar()
    with TemporaryDirectory() as tmp:
        binary = build(tmp)
        for v,d in seeds.items():
            n = v.translate(str.maketrans('12','21'))
            p,q = [excess(binary,x,d,'1') for x in (v,n)]
            assert [p,q] == [excess(binary,x,d,'2') for x in (v,n)]
            print(v,d,p,q, 'gaps',3*(q-p),q-p)
            for suffix in ('11122','11222','22111','22211','12201','21102'):
                orders = tuple(45*d+3*k if '0' not in suffix else 39*d+k for k in (p,q))
                word = v+suffix
                if len(word)==13:
                    measured = (2484,2502) if '0' not in suffix else (2124,2130)
                elif len(word)==17:
                    row = next(s.split() for s in (root/'cover/results.txt').read_text().splitlines()
                               if s.startswith(word+' '))
                    measured = tuple(max(map(int,row[i:i+2])) for i in (6,8))
                else:
                    row = next(s.split() for s in (root/'cover/checked19.txt').read_text().splitlines()
                               if s.startswith(word+' '))
                    measured = tuple(map(int,row[3:5]))
                assert orders==measured, (word,orders,measured)


if __name__=='__main__':
    main()
