"""All-length lookup and the two smaller offset-only exclusion tests."""
from periods import all_tables
from domain import data, tables
from decoder import read, HIT, LABEL, conflicts
from tails import orient
from pathlib import Path
from subprocess import run,check_output
from tempfile import TemporaryDirectory


def reduce_suffix(suffix):
    if len(suffix)<16 or len(suffix)%2 or set(suffix)-set('12'):
        return None
    if len(suffix)<=28:
        return suffix
    # Remove three oriented insertions at a time before the terminal six pairs.
    length=18+(len(suffix)-18)%12
    split=length-12
    block=orient(int(suffix[-12]),'2211')
    if suffix[split:-12]!=block*((len(suffix)-length)//4):
        return None
    return suffix[:split]+suffix[-12:]


def decoder(T):
    full,partial={},{}
    for x,t in zip(data(),T):
        full[read(x,LABEL)]=t
        for w,v in t.items():
            key=read(x,HIT),w
            old=partial.setdefault(key,v)
            assert old==v
            assert reduce_suffix(w)==w
            if len(w)>16:
                block=orient(int(w[-12]),'2211')
                assert reduce_suffix(w[:-12]+block*3+w[-12:])==w
    assert len(full)==64
    return full,partial


def analyze(T):
    A=data()
    short=tables()
    with TemporaryDirectory() as tmp:
        exe=str(Path(tmp)/'search')
        run(['c++','-std=c++17','-O3','../contact29/search.cpp','-o',exe],check=True)
        for mode,n in [('promise',3),('table',4)]:
            def drop(t):
                return [{k:v[0] for k,v in row.items()} for row in t]
            assert conflicts(A,T,mode)==conflicts(A,short,mode)
            D=conflicts(A,drop(T),mode)
            assert D==conflicts(A,drop(short),mode)
            answer=check_output([exe],input=str(n)+'\n'+'\n'.join(D),text=True)
            assert answer.startswith('none ')
            print(mode,len(D),n,answer.strip())


if __name__=='__main__':
    T=all_tables()
    full,partial=decoder(T)
    print('labels, promised keys',len(full),len(partial))
    analyze(T)
