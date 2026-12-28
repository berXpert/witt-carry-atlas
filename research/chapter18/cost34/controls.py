"""Two unprefixed wide rows via the corrected eleven-unit reducer."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys
src=Path('../scale13/reduce.cpp').read_text()
src=src[:src.index('    void next(')].replace('#include "unit.cpp"', Path('../scale13/unit.cpp').read_text().replace('N=1943','N=3645'))
src=src.replace('    void run(', '    Row A9in;\n    void run(').replace('Row A2=mul(A,A,490)', 'A9in=A; Row A2=mul(A,A,490)')
src+=r'''
    void next(const Row& R,const Row& S,int prefix){
        if(prefix!=1068 && prefix!=1132)return;
        for(int shift:{0,1,2}){
            Row P=R;
            for(int t=653;t<N;t++)P[t]=0;
            P[653]=shift;
            Row V=S;
            add(V,mul(P,P,701),0,-2,701);
            Row A=cube(P), B=cube(V);
            add(A,mul(A,P,701),486,2,1187);
            add(A,mul(V,V,701),486,-2,1187);
            add(A,mul(cube(P),mul(P,P,215),215),972,1,1187);
            add(B,mul(B,V,701),972,2,1673);
            add(B,cube(cube(cube(A9in))),1458,1,1673);
            Row U=B;
            add(U,mul(A,A,1673),0,-1,1673);
            assert(P[0]==1 && V[0]==2 && U[0]==1);
            assert(A[486]==2 && B[486]==0 && U[486]==2);
            for(int i=1;i<162;i++)assert(!P[i]&&!S[i]);
            for(int i=1;i<648;i++)if(i!=486)assert(!A[i]&&!U[i]);
            Row X=cube(A),Y=cube(U);
            add(X,mul(cube(A),A,1673),1458,1,3131);
            add(X,mul(U,U,1673),1458,-2,3131);
            add(X,mul(cube(A),mul(A,A,215),215),2916,1,3131);
            add(Y,mul(cube(U),U,500),2916,2,3416);
            for(auto &r:{X,Y}){
                for(int i:r)std::cout<<i;
                std::cout<<"\n";
            }
        }
    }
};
int main(int argc,char**argv){
    std::ifstream f(argv[1],std::ios::binary);
    for(int prefix:{1068,1132}){
        Record rec{};
        f.seekg(sizeof(rec)*(prefix/4));
        f.read(reinterpret_cast<char*>(rec.data()),rec.size());
        assert(f);
        Reduced r{};
        r.run(rec,prefix/4);
    }
}
'''
with TemporaryDirectory() as folder:
    path=Path(folder)/'controls.cpp'
    path.write_text(src)
    run(['c++','-std=c++17','-O3','-I../scale13',str(path),'-o',folder+'/controls'],check=True)
    results=run([folder+'/controls',sys.argv[1]],check=True,capture_output=True,text=True).stdout.splitlines()
expected=Path(sys.argv[2]).read_text().splitlines()
assert len(results)==12 and len(expected)==4
for i,prefix in enumerate((1068,1132)):
    for h in (0,1):
        rows=results[6*i+h:6*i+6:2]
        want=expected[2*i+h]
        assert all(len(x)==len(want)==3645 for x in rows)
        n=3417 if h else 3132
        print(prefix,'XY'[h],'through',n-1,'at 2916',want[2916])
        assert all(x[:n]==want[:n] for x in rows)
        if h:
            assert len(set(x[n] for x in rows))==3
            print('Y[3417] variants',*(x[n] for x in rows),'actual',want[n])

from runpy import run_path
from collections import Counter
f=run_path('../cost33/forms.py')
out=Counter()
for line in Path('../cost33/descent.txt').read_text().splitlines()[:-5]:
    w,s,g,d=line.split()
    w=w.translate(str.maketrans('12','21'))
    if not w.startswith(('211112122112212','211122122112212')):continue
    s,g,d=3-int(s),int(g),int(d)
    result=f['make'](w,s,g,d)
    assert result[:4]==(0,531441,'00000010210220120100','00000010210220120100')
    n,path=f['descend'](w+str(s*g%3)+str(s),3-s,1)
    assert n==1 and path!='opposite'
    out[w[:15]]+=1
assert sorted(out.values())==[16,16]
for k in sorted(out):print(k,'first step',out[k])
