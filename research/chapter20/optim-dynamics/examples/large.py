"""BPE nanochat enlargement, matched training streams, no pretrained weights."""
import json
from pathlib import Path

import torch
from torch.nn import functional as F
from nanochat.gpt import GPT,GPTConfig
from wittmove.language import LanguageWindows,language_metrics
from examples.model import REVISION
from wittrank.corpus import verify


SPAN = 64
BATCH = 4
CUT = 120
TOTAL = 360
LR = .0015


def corpus():
    import tokenizers
    source = Path("dist/shakespeare.txt").read_bytes()
    check = verify(source)
    c = LanguageWindows(source.decode(),span=SPAN,vocab_size=1024)
    c.metadata.update(sha256=check,version=tokenizers.__version__)
    return c


def loss(m,batch):
    x,t = batch
    z = m(x)[:,-SPAN:]
    return F.cross_entropy(z.flatten(0,1),t.flatten())


@torch.no_grad()
def evaluate(m,c):
    results = dict(params=sum(p.numel() for p in m.parameters()))
    for split in ("valid","test"):
        nats = 0.
        count = nbytes = 0
        for x,t in c.batches(split):
            z = m(x)[:,-SPAN:]
            nats += float(F.cross_entropy(z.flatten(0,1),t.flatten(),reduction="sum"))
            count += t.numel()
            nbytes += int(c.byte_lengths[t].sum())
        results[split] = language_metrics(nats,count,nbytes)
    return results


def write(out,path):
    Path(path).write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
