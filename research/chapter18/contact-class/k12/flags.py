"""Verify each search basis before changing coordinates."""
from pathlib import Path
import numpy as np
import subprocess,sys


def check(D,path,exe):
    lines=Path(path).read_text().split()
    assert len(lines)==7*23
    for i in range(7):
        M=np.array([list(map(int,l)) for l in lines[i*23:i*23+23]])
        w=M.copy()
        for j in range(23):
            k=j+np.flatnonzero(w[j:,j])[0]
            w[[k,j]]=w[[j,k]]
            w[j]=w[j]*w[j,j]%3
            w[j+1:]=(w[j+1:]-w[j+1:,j,None]*w[j])%3
        X=D@M.T%3
        X=X[X[:,0]==0,1:]
        assert X.any(1).all()
        data=''.join(' '.join(map(str,row))+'\n' for row in X)
        result=subprocess.check_output([exe],input=data.encode()).decode().strip()
        assert len(result.split())==23 and result.split()[-1]=='0'
        print('scalar',i,len(X),result,flush=True)


if __name__=='__main__':
    check(np.loadtxt(sys.argv[1],int),'k12/flags.txt',sys.argv[2])
