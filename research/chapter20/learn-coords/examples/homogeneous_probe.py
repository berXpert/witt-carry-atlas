"""Check calibration objectives on independent training draws and one AdamW step."""
from copy import deepcopy
import json
from pathlib import Path

import torch

from examples.homogeneous import loss,SEEDS,shuffle_
from examples.model import reload_model
from wittlearn.homogeneous import reparameterize_mlp_
from wittrank import Corpus


def first_step(model,batches,names):
    selected = {id(model.get_submodule(k).weight) for pair in names for k in pair}
    parameters = tuple(model.parameters())
    idx = [i for i,p in enumerate(parameters) if id(p) in selected]
    before,grads = [],[]
    for batch in batches:
        ce = loss(model,batch)
        grads.append(torch.autograd.grad(ce,parameters,allow_unused=True))
        before.append(float(ce.detach()))
    sensitivity = sum(float(g[i].double().square().sum()) for g in grads for i in idx)/len(batches)
    alignment = 0.
    after = []
    for k,batch in enumerate(batches):
        copy = deepcopy(model)
        opt = torch.optim.AdamW(copy.parameters(),lr=.001/40,weight_decay=.01)
        for j,p in enumerate(copy.parameters()):
            if grads[k][j] is None:
                continue
            p.grad = sum(g[j] for i,g in enumerate(grads) if i!=k)/(len(grads)-1)
            if j in idx:
                alignment += float((grads[k][j].double()*p.grad.sign()).sum())/len(batches)
        torch.nn.utils.clip_grad_norm_(copy.parameters(),1.)
        opt.step()
        with torch.no_grad():
            after.append(float(loss(copy,batch)))
    return dict(sensitivity=sensitivity,alignment=alignment,loss=before,updated=after,
                gain=sum(a-b for a,b in zip(before,after))/len(batches))


def trial(seed):
    model,_ = reload_model(f"dist/scale-900-{seed}.pt")
    names = [(k+".c_fc",k+".c_proj") for k,_ in model.named_modules() if k.endswith(".mlp")]
    corpus = Corpus()
    def batches(s):
        gen = torch.Generator().manual_seed(s)
        return [corpus.batch(16,gen) for _ in range(8)]
    data = batches(seed+16000)
    held = batches(seed+26000)
    rows = {}
    for mode in ("dense","sensitivity","alignment","shuffled","weights"):
        m = deepcopy(model)
        if mode!="dense":
            report = reparameterize_mlp_(m,names,degree=2,objective="alignment" if mode=="shuffled" else mode,
                                         calibration=data,loss=loss)
            if mode=="shuffled":
                shuffle_(m,model,names,report.scales,seed)
        rows[mode] = first_step(m,held,names)
        assert max(abs(x-y) for x,y in zip(rows[mode]["loss"],rows["dense"]["loss"]))<2e-6
        print(seed,mode,"gain",rows[mode]["gain"],flush=True)
    return rows


if __name__=="__main__":
    torch.set_num_threads(1)
    records = {seed:trial(seed) for seed in SEEDS}
    Path("results/homogeneous-probe.json").write_text(json.dumps(records,indent=2)+"\n")
