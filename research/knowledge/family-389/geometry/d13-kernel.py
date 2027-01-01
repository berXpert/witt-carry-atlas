#!/usr/bin/env python3
"""D13 same-even-code postprocessing: exhaustive projective kernel-line test.

Run from a pinned Atlas checkout, e11205190e3b1454f0d5f5bb19f906445ddb5986.
Input can be D11 npy data or orbit6 rows.cpp output. A bounded prefix
of the latter suffices for a negative verdict if every line is covered.
No assertion about arbitrary new forms on raw X.
"""
import argparse
import json
import sys
import hashlib
from itertools import product
from pathlib import Path
import numpy as np

def load_rows(repo, rows_path, max_z):
    import os
    old=os.getcwd()
    os.chdir(repo/"research/chapter18/duality/review11")
    sys.path[:0]=["../review10","../orbit9"]
    from verify import scan, canon, silent, q256
    records={}
    for line in rows_path.read_text().splitlines():
        pieces=line.split()
        if len(pieces)!=4 or len(pieces[2])!=972 or len(pieces[3])!=972:
            continue
        z,w,A,B=pieces
        if not z.isdecimal():
            continue
        z=int(z)
        if q256(z)!=z or z>=max_z:
            continue
        assert (z,w) not in records
        records[z,w]=line+"\n"
    W=silent(13)
    assert set(W)=={"1211111121222","1211112121222","2122221212111","2122222212111"}
    complete_z=sorted(z for z in set(z for z,w in records)
                      if all((z,w) in records for w in W))
    ordered=[records[z,w] for z in complete_z for w in W]
    labels=[(z,w) for z in complete_z for w in W]
    # Spawned workers can resolve a different Atlas module named verify.
    keys=[scan(line) for line in ordered]
    canonical=[canon(v[:675]) for x,y,v in keys]
    X=np.frombuffer(b"".join(canonical),dtype=np.uint8).reshape(-1,675)
    assert np.all(X[:,135]==2) and not X[:,1:135:2].any()
    assert all(x+y==3 and y==b[0] for (x,y,v),b in zip(keys,canonical))
    os.chdir(old)
    return X,labels

def projective_direction(v):
    v=np.array(v,dtype=np.int32)%3
    idx=np.flatnonzero(v)
    assert len(idx)
    return tuple((v*int(v[idx[0]]))%3)

def matrix(repo):
    p=repo/"research/chapter18/duality/review13/even.txt"
    G=np.zeros((675,7),dtype=np.int32)
    for line in p.read_text().splitlines():
        j,s=line.split();G[int(j)]=list(map(int,s))
    assert np.count_nonzero(G.any(axis=1))==22
    assert not G[1::2].any()
    return G

def test(X,labels,G):
    assert X.shape[1]==675 and np.all(X[:,135]==2)
    assert len(np.unique(X,axis=0))==len(X)
    E=X.astype(np.int32)@G%3
    b=((X[:,659].astype(np.int32)-X[:,671].astype(np.int32))**2)%3
    assert len(np.unique(np.column_stack((E,b)),axis=0))==len(X)
    signed=np.vstack((np.column_stack((E,(X[:,659].astype(np.int32)-X[:,671])%3)),np.column_stack((E,-(X[:,659].astype(np.int32)-X[:,671])%3))))
    full=(len(X)==1024)
    bins=[int((b==j).sum()) for j in (0,1)]
    assert bins[0]+2*bins[1]==len(np.unique(signed,axis=0))
    if full:
        assert bins==[364,660]
        assert len(np.unique(E,axis=0))==894
        assert len(np.unique(signed,axis=0))==1684
        assert len(np.unique(X[:,::2],axis=0))==1012
        assert len(np.unique(X[:,1::2],axis=0))==514
    dirs=[v for v in product(range(3),repeat=7) if any(v) and next(x for x in v if x)==1]
    assert len(dirs)==1093
    witnesses={}
    bin_covered=[]
    for j in (0,1):
        ix=np.flatnonzero(b==j)
        used=set()
        for a,i in enumerate(ix):
            for k in ix[a+1:]:
                d=projective_direction(E[i]-E[k])
                used.add(d)
                witnesses.setdefault(d,[int(i),int(k),j])
        bin_covered.append(len(used))
    missing=sorted(set(dirs)-witnesses.keys())
    result={"rows":len(X),"full":full,"bins":bins,
        "within_bin_pairs":sum(n*(n-1)//2 for n in bins),
        "projective_directions":1093,"covered":len(witnesses),
        "covered_by_bin":bin_covered,"missing_count":len(missing),
        "missing":["".join(map(str,d)) for d in missing],
        "verdict":"no rank-six linear postprocessing on current even codes" if not missing else
                  ("rank-six postprocessing exists (missing directions are possible kernels)" if full else
                   "inconclusive on full D11 dataset: missing directions may occur later"),
        "rows_sha256":hashlib.sha256(X.tobytes()).hexdigest()}
    # Witnesses are in the same order as labels from rows file (or NPY indices).
    # Save a compact certificate including observed E and b for each label.
    cert={"result":result,
        "data":[[label,"".join(map(str,e)),int(bit)] for label,e,bit in zip(labels,E,b)],
        "witnesses":{"".join(map(str,d)):v for d,v in sorted(witnesses.items())}}
    return cert

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--repo",type=Path,required=True)
    ap.add_argument("--rows",type=Path)
    ap.add_argument("--npy",type=Path)
    ap.add_argument("--max-z",type=int,default=258)
    ap.add_argument("--certificate",type=Path)
    args=ap.parse_args()
    repo=args.repo.resolve()
    if args.rows:
        X,labels=load_rows(repo,args.rows.resolve(),args.max_z)
    elif args.npy:
        X=np.load(args.npy)
        labels=list(range(len(X)))
    else:
        ap.error("supply --rows or --npy")
    cert=test(X,labels,matrix(repo))
    if args.certificate:
        args.certificate.write_text(json.dumps(cert,indent=2)+"\n")
    print(json.dumps(cert["result"],indent=2))

if __name__=="__main__":
    main()
