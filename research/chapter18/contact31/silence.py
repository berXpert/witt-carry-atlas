from wide import *
from periods import all_tables
from subprocess import check_output,run
from tempfile import TemporaryDirectory
from pathlib import Path


def search(T):
    labels=data()
    S=[{k:v[0]==52 for k,v in row.items()} for row in T]
    D=conflicts(labels,S,'promise')
    print('directions',len(D),flush=True)
    with TemporaryDirectory() as tmp:
        exe=str(Path(tmp)/'search')
        run(['c++','-std=c++17','-O3','../contact29/search.cpp','-o',exe],check=True)
        for n in (2,3):
            out=check_output([exe],input=str(n)+'\n'+'\n'.join(D),text=True)
            print(n,out.strip(),flush=True)
            if n==2:assert out.startswith("none ")
            else:
                cols=tuple(map(int,out.split("nodes")[0].split()))
                assert cols==(17,10,9,3,0,0,0,1,0,0)
                assert all(any(sum(int(a)*(b//3**i%3) for a,b in zip(w,cols))%3 for i in range(3)) for w in D)
                break


if __name__=='__main__':
    search(all_tables())
