"""Check fixed-length access in the projective lift through slot four."""
from survival import seed, pairs, index, states, run_path
run=run_path('../mid35/verify.py')['run']
for l in (1,2):
    jet,(x,y)=seed(l,4,[(1,1)]*2)
    assert x or y
    start=(jet,index(l,jet[1][0],x,y))
    layer={start}
    for n in range(1,51):
        new=set()
        for j,i in layer:
            for pair in pairs:
                k,(a,b)=run(j,states[i][1],[pair])
                if a or b:
                    new.add((k,index(l,k[1][0],a,b)))
        print(l,n,len(new),int(start in new))
        layer=new
        if len(layer)==12*3**8: break
    assert len(layer)==12*3**8
