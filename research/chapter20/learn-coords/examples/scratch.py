"""One matched, from-initialization nanochat run in a fresh CPU process."""
import argparse
import json
from pathlib import Path
import resource
import sys
from time import perf_counter

import torch
from wittrank import Corpus
from examples.model import (GPT, GPTConfig, REVISION, evaluate, train, reload_model, save_model)


def peak():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(2**20 if sys.platform=="darwin" else 1024)


def tensor_bytes(items):
    return sum(x.numel()*x.element_size() for x in items if torch.is_tensor(x))


def run(seed,mode):
    c = Corpus()
    width = {"narrow136":136,"narrow96":96}.get(mode,192)
    config = GPTConfig(sequence_len=64,vocab_size=c.vocab,n_layer=4,n_head=4,
                       n_kv_head=4,n_embd=width,window_pattern="L")
    stem = f"scratch-{mode}-{seed}"
    start = perf_counter()
    if mode in ("dense","narrow136","narrow96"):
        torch.manual_seed(seed)
        m = GPT(config,pad_vocab_size_to=1)
        m.init_weights()
        ranks = {}
    else:
        from wittlearn.scratch import build_factorized_nanochat
        keep = .25 if mode.startswith("quarter") else .5
        m,ranks = build_factorized_nanochat(config,seed=seed,fraction=keep,
                                            method=mode.partition("-")[2] or "orthogonal")
    init_seconds = perf_counter()-start
    payload = dict(model=tensor_bytes(m.parameters()),buffers=tensor_bytes(m.buffers()))
    def measure(opt,args,kwargs):
        payload["grad"] = tensor_bytes(p.grad for p in m.parameters())
        payload["adam"] = tensor_bytes(t for state in opt.state.values() for t in state.values())
        hook.remove()
    from torch.optim.optimizer import register_optimizer_step_post_hook
    hook = register_optimizer_step_post_hook(measure)
    start = perf_counter()
    try:
        prefix = train(m,c,seed+1000,900,.003)
        print(stem,"prefix",prefix,flush=True)
        continuation = train(m,c,seed+8000,300,.001)
    finally:
        hook.remove()
    elapsed = perf_counter()-start
    high = peak()
    path = Path(f"dist/{stem}.pt")
    save_model(m,c.alphabet,path,ranks)
    restored,alphabet = reload_model(path)
    assert alphabet==c.alphabet
    sample = torch.arange(32).view(1,32)
    torch.testing.assert_close(restored(sample),m(sample),rtol=0,atol=0)
    final = evaluate(restored,c)
    record = dict(seed=seed,mode=mode,corpus=c.sha256,config=vars(config),revision=REVISION,
                  ranks=ranks,prefix=prefix,train=continuation,final=final,
                  init_seconds=init_seconds,train_seconds=elapsed,peak_mib=high,
                  state_bytes=payload,checkpoint_bytes=path.stat().st_size)
    Path(f"results/{stem}.json").write_text(json.dumps(record,indent=2)+"\n")
    print(stem,final,"seconds",elapsed,"peak MiB",high,flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("mode",choices=("dense","half","quarter","half-unit","half-iid","narrow136","narrow96"))
    cli.add_argument("seed",type=int)
    args = cli.parse_args()
    torch.set_num_threads(1)
    run(args.seed,args.mode)
