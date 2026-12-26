"""Direct integral checks of both branch transfers and the first mismatch."""
from pathlib import Path
import subprocess,sys
from tempfile import TemporaryDirectory
import numpy as np

D=Path(__file__).resolve().parents[1]
def build(tmp):
    src=(D/'ancestry/scan.cpp').read_text()
    src=src[:src.index('void visit(')]+r'''
void emit(const State& s){
    for(auto c:s[0])cout<<char('0'+c%3);
    cout<<" ";
}
void branches(const State& s,int b){
    State z=child(s,0);
    emit(child(child(z,3-b),3-b));
    emit(child(child(child(z,b),b),0));
}
void visit(const State& s,int w,int left){
    if(left){
        int size=p3[left-1];
        for(int x=0;x<3;x++){
            int t=w*3+x;
            if(todo[(t+1)*size]>todo[t*size]) visit(child(s,x),t,left-1);
        }
        return;
    }
    int b=out[w].d;
    emit(s);branches(s,b);
    for(int a:{3-b,b}){
        State h=child(child(s,0),a);
        emit(h);branches(h,a);
    }
    cout<<"\n";
}
'''+src[src.index('int main('):]
    src=src.replace('for(cap=128;;cap*=2){','''cin>>cap;
    int idx,b;
    while(cin>>idx>>b)out[idx].d=b;
    {''').replace('(!out[i].d)','(out[i].d!=0)').replace('if(!todo.back()) break;','').replace('n+2;i++','n+7;i++')
    src=src[:src.index('    for(auto r:out)')]+'}\n'
    (tmp/'jets.cpp').write_text(src)
    subprocess.run(['g++','-O3',str(tmp/'jets.cpp'),'-lgmpxx','-lgmp','-o',str(tmp/'jets')],check=True)
def check(line,r):
    a,f,g,s,F,G,t,H,I=[np.frombuffer(v,dtype=np.uint8).astype('int64')-48 for v in line.split()]
    def mul(x,y):return np.convolve(x,y)[:16*r]%3
    def quad(x):
        y=mul(x,x)
        return mul(y,y)
    for x,y in [(F,mul(quad(s),f)),(I,mul(quad(t),g))]:
        assert np.array_equal(x,y)
    for v in (G-H,I-F):
        assert not np.any(v[:15*r]%3) and v[15*r]%3==a[r]!=0
    assert min(np.flatnonzero(G))==min(np.flatnonzero(H))==14*r
    assert f[:6*r+1].sum()==g[:6*r+1].sum()==0
with TemporaryDirectory() as tmp:
    build(Path(tmp))
    for n in range(1,8):
        groups={}
        for i,line in enumerate((Path(sys.argv[1])/f'atlas{n}').read_text().splitlines()):
            r,h,p,q=map(int,line.split())
            if i%3 and h==2*r:
                groups.setdefault(r,[]).append((i,1 if p>q else 2))
        for r,target in groups.items():
            data=str(16*r)+'\n'+''.join(f'{i} {b}\n' for i,b in target)
            out=subprocess.check_output([tmp+'/jets',str(n)],input=data.encode()).splitlines()
            assert len(out)==len(target)
            for line in out:check(line,r)
        print(n,sum(map(len,groups.values())),max(groups),flush=True)
