"""Compare projection programs from identical earlier compact starts."""
from dataclasses import asdict
from time import perf_counter

import torch
from examples import large as lm
from examples.runs import update
from wittstep.products import costs,reassociate,fold_expensive,choose_products


def prepare(m,c,s,mode):
    rows = lm.BATCH*(2*lm.SPAN-1)
    table = costs(m,rows)
    aux = torch.Generator().manual_seed(s+42000)
    probe = c.batch(4,aux)[0]
    start = perf_counter()
    extra = {}
    if mode=="fold":
        result = fold_expensive(m)
    elif mode=="associate":
        result = reassociate(m)
    elif mode=="future":
        batches = [c.batch(4,aux) for _ in range(4)]
        result,extra = choose_products(m,batches=batches,rows=rows,
            optimizer=lambda net:torch.optim.AdamW(net.parameters(),lr=lm.LR,weight_decay=.01),
            advance=lambda net,opt,b,j:update(net,opt,b,lm.CUT+j-1,"plain"),
            probe=lambda net:net(probe)[:,-lm.SPAN:],limit=.2)
    else:
        raise ValueError(mode)
    elapsed = perf_counter()-start
    with torch.no_grad():
        ref = m(probe)
        gap = float((result(probe)-ref).norm()/ref.norm())
        assert gap<1e-4
    old = sum(c.factored for c in table.values())
    new = old
    if mode=="associate":
        new = sum(min(c.associated,c.factored) for c in table.values())
    elif mode=="fold":
        new = sum(min(c.folded,c.factored) for c in table.values())
    else:
        new -= extra["savings"]
    return result,dict(search=extra,setup_s=elapsed,relative=gap,before=old,after=new,
                       table={k:asdict(c) for k,c in table.items()})
