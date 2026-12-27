"""Extract the normalized first Euler term for all eight exceptions."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys
from minus import failures

base=Path('../scale13').resolve()
src=(base/'reduce.cpp').read_text()
src=src[:src.index('    void next(')]+r'''
    void next(const Row& A,const Row& B,int prefix){
        // DISPATCH
    }
    void measure(const Row&A,const Row&B,int j1,int j2,int i,int j,int t,int expected){
        Row V=B,X=cube(A);
        add(V,mul(A,A,814),0,-j1,814);
        add(X,mul(cube(A),A,814),486,j1,1300);
        add(X,mul(V,V,814),486,-j2,1300);
        add(X,mul(cube(A),mul(A,A,328),328),972,1,1300);
        Row U3=cube(V),W=U3;
        add(W,mul(U3,V,814),972,j2,1786);
        Row P=mul(X,X,1058),Y=W;
        add(Y,P,0,-i,1058);
        Row D=P;
        add(D,Y,0,j,1058);
        D=mul(D,X,1058);
        int start=D[0]?728:1214, end=D[0]?1084:1786;
        for(int r=start;r<=end;r++)if(r%3){
            int sum=0;
            for(int k=728;k<=r-(D[0]?0:486);k++)sum+=i*D[r-k]*(k%3)*X[k];
            for(int k=1214;k<=r;k++)sum+=j*Y[r-k]*(k%3)*W[k];
            if(sum%3){
                int c=t*sum%3;
                assert(c==1 && r==expected);
                hist[2*(r-728)+c]++;
                if(trace)std::cout<<"unprefixed "<<10206+r<<" "<<c<<"\n";
                return;
            }
        }
        assert(false);
    }
};
'''+src[src.index('int main'):]
src=src.replace('32076+i','10206+728+(i-1)/2<<" "<<(i-1)%2+1')
cases=list(failures())
# Dispatch one marked row-13 pair, then one marked row-15 pair.
lines=[]
for w,t,lead in cases:
    code=int(w[:11].translate(str.maketrans('12','01')),2)
    lines.append((code,list(map(int,w[11:15]))+[t,1268 if lead==1 else 788]))
# Prefixes may occur more than once.
src=src.replace('// DISPATCH', '\n'.join(
    'if(prefix==%d)measure(A,B,%s);'%(k,','.join(map(str,fields))) for k,fields in lines))
with TemporaryDirectory() as tmp:
    cpp=Path(tmp)/'main.cpp'
    cpp.write_text(src)
    run(['c++','-I',str(base),'-O3','-std=c++17','-pthread',str(cpp),'-o',tmp+'/scan'],check=True)
    run([tmp+'/scan',sys.argv[1],'403'],check=True)
