"""Read-only extraction of Qwen final states and sufficient statistics for exact NLL."""
import argparse
from contextlib import closing
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import llama_cpp as llama
import numpy as np
import torch

TAGS = {"thinking":"4b","instruct":"4b-instruct-2507-q4_K_M"}


def locate(label):
    root = Path.home()/".ollama/models"
    manifest = root/"manifests/registry.ollama.ai/library/qwen3"/TAGS[label]
    record = json.loads(manifest.read_text())
    model, = [x for x in record["layers"] if x["mediaType"]=="application/vnd.ollama.image.model"]
    path = root/"blobs"/model["digest"].replace(":","-")
    if not path.is_file() or path.stat().st_size!=model["size"]:
        raise ValueError("missing local Qwen weights")
    return path,model


def windows(replication=False):
    raw = Path("dist/shakespeare.txt").read_bytes()
    assert sha256(raw).hexdigest()=="86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed"
    text = raw.decode()
    a,b = len(text)*9//10,len(text)*19//20
    def select(block,count):
        starts = np.linspace(0,len(block)-320,count,dtype=int)
        if replication:
            eligible = [j for j in range(0,len(block)-319,320) if all(abs(j-i)>=320 for i in starts)]
            assert len(eligible)>=4*count
            starts = [eligible[i] for i in np.linspace(0,len(eligible)-1,4*count,dtype=int)]
        return [block[j:j+320] for j in starts]
    return {"train":select(text[:a],24),"valid":select(text[a:b],6),"test":select(text[b:],8)}


def open_model(path,embedding):
    return llama.Llama(model_path=str(path),n_ctx=256,n_batch=256,n_ubatch=256,
                       n_threads=1,n_threads_batch=1,n_gpu_layers=-1,
                       embedding=embedding,logits_all=not embedding,flash_attn=True,
                       pooling_type=llama.LLAMA_POOLING_TYPE_NONE if embedding else llama.LLAMA_POOLING_TYPE_UNSPECIFIED,
                       verbose=False)


@torch.no_grad()
def cache(source,replication=False):
    path,model = locate(source)
    label = ("repeat-" if replication else "")+source
    data = windows(replication)
    before = perf_counter()
    with closing(open_model(path,True)) as lm:
        print(label,lm.n_embd(),lm.n_vocab(),lm.metadata["general.name"],flush=True)
        records = {k:[] for k in data}
        for split,parts in data.items():
            for part in parts:
                ids = lm.tokenize(part.encode())
                assert 10<len(ids)<=256 and lm.detokenize(ids)==part.encode()
                hidden = torch.tensor(lm.embed(part,normalize=False,truncate=False))
                assert hidden.shape==(len(ids),2560) and torch.isfinite(hidden).all()
                records[split].append((ids,hidden[:-1].clone()))
            print(label,split,"states",sum(len(v) for _,v in records[split]),flush=True)
    state_s = perf_counter()-before
    common = Counter(y for ids,_ in records["train"] for y in ids[1:])
    vocab = [token for token,_ in common.most_common(256)]
    assert len(vocab)==256
    out = {}
    start = perf_counter()
    with closing(open_model(path,False)) as lm:
        remap = torch.full((lm.n_vocab(),),len(vocab),dtype=torch.long)
        remap[vocab] = torch.arange(len(vocab))
        for split,parts in records.items():
            rows = []
            for ids,hidden in parts:
                lm.reset()
                lm.eval(ids)
                y = torch.tensor(ids[1:])
                z = torch.from_numpy(lm.scores[:len(y)])
                norm = z.logsumexp(1)
                nll = norm-z.gather(1,y[:,None]).flatten()
                common_logits = z[:,vocab]
                # Collapse all unchanged logits into one exact log-sum-exp.
                z[:,vocab] = -torch.inf
                rest = z.logsumexp(1)
                logits = torch.cat((common_logits,rest[:,None]),dim=1)
                target = remap[y]
                offset = nll-torch.nn.functional.cross_entropy(logits,target,reduction="none")
                assert torch.isfinite(logits).all()
                torch.testing.assert_close(logits.logsumexp(1),norm,rtol=1e-5,atol=1e-5)
                rows.append((hidden,logits,target,offset,nll))
            out[split] = tuple(torch.cat(z) for z in zip(*rows))
            print(label,split,"loss",float(out[split][-1].mean()),flush=True)
        name = lm.metadata["general.name"]
        width = lm.n_vocab()
    info = dict(tag=TAGS[source],model=model,name=name,vocab_size=width,
                package=llama.__version__,state_s=state_s,logit_s=perf_counter()-start)
    for split,(x,z,y,delta,nll) in out.items():
        info[split] = dict(tokens=len(y),selected=int((y<256).sum()),nll=float(nll.double().mean()),
                           shape=list(x.shape),token_hash=sha256(
                           json.dumps([ids for ids,_ in records[split]]).encode()).hexdigest())
    torch.save(dict(splits=out,vocab=vocab),f"dist/qwen-{label}.pt")
    Path(f"results/qwen-cache-{label}.json").write_text(json.dumps(info,indent=2)+"\n")


if __name__=="__main__":
    torch.set_num_threads(1)
    cli = argparse.ArgumentParser()
    cli.add_argument("--labels",nargs="+",choices=TAGS,default=["instruct","thinking"])
    cli.add_argument("--replication",action="store_true")
    args = cli.parse_args()
    for label in args.labels:
        cache(label,args.replication)
