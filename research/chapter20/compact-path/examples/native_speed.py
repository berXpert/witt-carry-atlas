"""Interleaved one-thread latency measurements including activation quantization."""
import argparse
from hashlib import sha256
from pathlib import Path
from statistics import median
from time import perf_counter_ns

import torch

from examples.large import corpus,write
from examples.model import reload_model
from examples.native_eval import PRIOR,DENSE
from examples.native_mixed import calibrate
from wittstep.native import backend,native_model
from wittalgebra.observe import IOProjection


class Cache:
    """Minimal storage implementing the pinned CPU GPT's cache protocol."""
    def __init__(self,cfg):
        self.n_layers = cfg.n_layer
        self.data = torch.empty((cfg.n_layer,2,1,cfg.sequence_len,cfg.n_kv_head,
                                 cfg.n_embd//cfg.n_head))
        self.cache_seqlens = torch.zeros(1,dtype=torch.int32)
        self.prev_embedding = None

    def get_pos(self):
        return int(self.cache_seqlens[0])

    def advance(self,count):
        self.cache_seqlens.add_(count)

    def get_layer_cache(self,index):
        return self.data[index].unbind(0)


def median_table(title,samples):
    print(title,*(f"{key} {median(row):.2f}" for key,row in samples.items()),flush=True)


def measure(title,functions,rounds,repeat):
    samples = {k:[] for k in functions}
    keys = list(samples)
    for j in range(rounds+3):
        i = j%len(keys)
        for k in keys[i:]+keys[:i]:
            fn = functions[k]
            t = perf_counter_ns()
            for _ in range(repeat):
                fn()
            elapsed = (perf_counter_ns()-t)/(1e3*repeat)
            if j>=3:
                samples[k].append(elapsed)
    median_table(title,samples)
    return samples


def decode(models,x,window):
    caches = {k:Cache(m.config) for k,m in models.items()}
    keys = list(caches)
    samples = {k:[] for k in keys}
    values = {k:[] for k in keys}
    probes = {}
    for k,m in models.items():
        m(x[:,:window],kv_cache=caches[k])
    for j in range(window,x.size(1)):
        i = j%len(keys)
        token = x[:,j:j+1]
        for k in keys[i:]+keys[:i]:
            start = perf_counter_ns()
            value = models[k](token,kv_cache=caches[k])
            samples[k].append((perf_counter_ns()-start)/1e3)
            values[k].append(value)
    for k,m in models.items():
        ref = m(x)[:,window:]
        output = torch.cat(values[k],1)
        assert output.shape==ref.shape and caches[k].get_pos()==x.size(1)
        probes[k] = dict(relative=float((output-ref).norm()/ref.norm()),
                         changes=int((output.argmax(-1)!=ref.argmax(-1)).sum()))
    median_table("cached token",samples)
    print("cached vs full",probes,flush=True)
    return samples,probes


@torch.inference_mode()
def timing(source,dense,s):
    c = corpus()
    ref = source/"dist"/f"deploy-{s}.pt"
    control = dense/"dist"/f"large-dense-{s}.pt"
    full,vocab = reload_model(control)
    model,key = reload_model(ref)
    assert key==vocab==c.metadata["tokenizer"]
    models = {"dense":full,"compact":model}
    for key in ("88","84","48","44"):
        models[key] = native_model(model,weight_bits=int(key[0]),hidden_bits=int(key[1]))
    backend()
    models["mixed"],_ = calibrate(model,c,s)
    x,_ = next(c.batches("test"))
    short = x[:1].contiguous()
    tok,cached = decode(models,short,31)
    prefill = measure("prefill",{k:(lambda m=m:m(short)) for k,m in models.items()},14,1)
    batch = measure("four prompts",{k:(lambda m=m:m(x[:4])) for k,m in models.items()},7,1)
    # Fast-path timing includes Python call overhead and result allocation.
    layer_times = {}
    layers = {k:m for k,m in model.named_modules() if type(m) is IOProjection}
    names = [max((k for k in layers if k.endswith(suffix)),key=lambda k:len(layers[k].down))
             for suffix in ("attn.c_q","mlp.c_fc","mlp.c_proj")]
    generator = torch.Generator().manual_seed(17)
    for name in names:
        layer = layers[name]
        others = {k:m.get_submodule(name) for k,m in models.items()}
        row = dict(shape=[layer.i,len(layer.down),layer.o])
        for length in (1,127):
            z = torch.randn(length,layer.i,generator=generator)
            row[str(length)] = measure(name+" "+str(length),
                {k:(lambda m=m:m(z)) for k,m in others.items()},21,10 if length==1 else 2)
        layer_times[name] = row
    result = dict(seed=s,backend=backend(),model=sha256(ref.read_bytes()).hexdigest(),
                  dense=sha256(control.read_bytes()).hexdigest(),token_us=tok,cache_checks=cached,
                  prefill_us=prefill,prefill4_us=batch,layer_us=layer_times)
    write(result,f"results/native-speed-{s}.json")


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--source",type=Path,default=PRIOR)
    p.add_argument("--dense",type=Path,default=DENSE)
    p.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    a = p.parse_args()
    torch.set_num_threads(1)
    for s in a.seeds:
        timing(a.source,a.dense,s)
