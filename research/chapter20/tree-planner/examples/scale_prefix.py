"""Matched upstream nanochat training prefix with saved intervention points."""
import argparse
import json
from pathlib import Path

import torch
from wittrank import Corpus
from nanochat.gpt import GPT,GPTConfig
from examples.scale_model import train,save_model,REVISION


def run(seed):
    c = Corpus()
    torch.manual_seed(seed)
    config = GPTConfig(sequence_len=64,vocab_size=c.vocab,n_layer=4,n_head=4,
                       n_kv_head=4,n_embd=192,window_pattern="L")
    dense = GPT(config,pad_vocab_size_to=1)
    dense.init_weights()
    def keep(step,m):
        if step%100==0:
            print(seed,step,flush=True)
        if step in (300,600,900):
            save_model(m,c.alphabet,f"dist/scale-{step}-{seed}.pt")
    stats = train(dense,c,seed+1000,900,.003,callback=keep)
    record = dict(seed=seed,revision=REVISION,config=vars(config),corpus=c.sha256,prefix=stats)
    Path(f"results/scale-prefix-{seed}.json").write_text(json.dumps(record,indent=2)+"\n")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=(35,58,81))
    args = cli.parse_args()
    torch.set_num_threads(1)
    for seed in args.seeds:
        run(seed)
