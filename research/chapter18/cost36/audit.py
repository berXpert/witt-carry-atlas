"""Forward-versus-reverse midpoint check, and direct ghosts at the last boundary."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

code=Path('../cost33/forms.py').read_text()
code=code.replace('4782969','14348907').replace('387420489','1162261467')
ns={'__name__':'forward'}
exec(code,ns)
make=ns['make']
def check(w,s,g,d,p,record):
    depth,k,x,y,c,tags=make(w,s,g,d,p)
    prefix,t,cut,_,_=record.split()
    tail=w[11:15]+x+y+str(depth)+str(int('0x' in tags.split(',')))+''.join(str(s*int(v)%3) for v in c)+str(int(bool(p)))
    assert int(prefix)==int(w[:11].translate(str.maketrans('12','01')),2)
    assert (tail,k)==(t,int(cut)),(record,tail,k)
    return k

def replay():
    folder=Path(sys.argv[1])
    classes=Counter()
    with open(sys.argv[2]) as f, (folder/'minus').open() as rows:
        for line in f:
            if line.startswith('delay'):break
            w,s,g,d=line.split()
            a,b=next(rows),next(rows)
            key=(d,g,a.split()[2],a.split()[1][45])
            if classes[key]<2:
                check(w,int(s),int(g),int(d),0,a)
                check(w.translate(str.maketrans('12','21')),3-int(s),int(g),int(d),0,b)
            classes[key]+=1
        assert not rows.read() and sum(classes.values())==1164152
    print('minus',len(classes),sum(min(2,n)*2 for n in classes.values()))
    classes.clear()
    with (folder/'jobs').open() as f, (folder/'plus').open() as rows:
        for line in f:
            prefix,t,p,s,q=line.split()
            w=''.join(str(int(c)+1) for c in f'{int(prefix):011b}')+t
            a=next(rows)
            key=(p,s,q,a.split()[2],a.split()[1][45])
            if classes[key]<2:check(w,1,0,0,int(p),a)
            classes[key]+=1
        assert not rows.read() and sum(classes.values())==225112
    print('plus',len(classes),sum(min(2,n) for n in classes.values()))
    raw=Path(sys.argv[3]).read_text().split()
    assert len(raw)==4
    with (folder/'tied').open() as f:
        records=[a.split() for a in f if a.split()[0] in ('1068','1132') and a.split()[1][:4]=='2212']
    assert len(records)==2
    for prefix,t,k,*_ in sorted(records):
        i=0 if prefix=='1068' else 2
        X,Y=raw[i:i+2]
        assert t[44:46]=='01' and int(t[64:])==16 and int(k)==531441
        assert t[4:10]==t[24:30]=='000000'
        out=[0]*731
        for j in range(14):
            for a in range(730//3**j+1):
                out[a*3**j]+=int(t[10+j])*int(X[2187+a])+int(t[30+j])*int(Y[2187+a])
        out[729]+=int(t[46])
        assert [v%3 for v in out]==[0]*730+[2]
        print(prefix,'at',730*3**6,'trit',out[-1]%3)

if __name__=='__main__':replay()
