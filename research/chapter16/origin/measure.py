from pathlib import Path
import sys,numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'alternative'))
from atlas_wire import responses,dense_rank
def flag(n):
    return np.array([int(p!=q) for _,_,p,q in (map(int,l.split()) for l in (Path(sys.argv[1])/f'atlas{n}').read_text().splitlines())],dtype=np.int16)
def ranks(Y,n):
    return [int(dense_rank(Y.reshape(3**k,-1))) for k in range(1,n+1)]
if __name__=='__main__':
    for n in range(1,13):
        y=flag(n)
        print(n,int(y.sum()),ranks(y,n),flush=True)
