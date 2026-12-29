from inputs import *
from rows import silent
from invariant import check,measure,canon
from direct import direct
from fixed import verify
from smallsupport import narrow
from multiprocessing import Pool


def run(file,ghost,directions):
    lines=open(file).readlines()
    assert lines.pop().strip()=='fixed 967' and len(lines)==3872
    words=silent(13)
    assert len(words)==4
    for i,line in enumerate(lines):
        z,w,a,b=line.split()
        assert (int(z),w)==(i//4,words[i%4]) and len(a)==len(b)==972
    direct(lines,ghost)
    with Pool(5) as pool:
        E=np.array(pool.map(row,lines,chunksize=8)).reshape(968,4,1458)
        verify(E[:,:,:1305],directions)
        narrow(E[:258,:,:1305])
        vals=pool.map(measure,lines,chunksize=8)
        k=sorted(set(vals))
        D=dict(zip(k,pool.map(canon,k,chunksize=5)))
    V=np.array([list(D[v]) for v in vals],dtype=np.uint8).reshape(-1,4,676)
    check(lines,V)


if __name__=='__main__':
    run(*sys.argv[1:])
