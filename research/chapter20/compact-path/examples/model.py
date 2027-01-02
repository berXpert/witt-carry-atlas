"""Optional CPU experiment against upstream karpathy/nanochat, no pretrained weights."""
from pathlib import Path

import torch
from nanochat.gpt import GPT,GPTConfig


REVISION = "92d63d4e8bb4df75c3b71618f31ddde2378b2bcd"


def replace(m,name,new):
    path,attr = name.rsplit(".",1)
    setattr(m.get_submodule(path),attr,new)


@torch.no_grad()
def reload_model(path):
    from wittalgebra.observe import load_projection
    ckpt = torch.load(path,map_location="cpu",weights_only=True)
    if ckpt["revision"]!=REVISION:
        raise ValueError("unexpected nanochat revision")
    m = GPT(GPTConfig(**ckpt["config"]),pad_vocab_size_to=1)
    m.init_weights()
    for name in ckpt["ranks"]:
        weights = {k[len(name)+1:]:v for k,v in ckpt["state"].items() if k.startswith(name+".")}
        replace(m,name,load_projection(weights,[1]))
    m.load_state_dict(ckpt["state"])
    return m.eval(),ckpt["alphabet"]


def save_model(m,alphabet,filename,ranks=None):
    path = Path(filename)
    tmp = path.with_suffix(".tmp")
    torch.save(dict(config=vars(m.config),state=m.state_dict(),ranks=ranks or {},
                    alphabet=alphabet,revision=REVISION),tmp)
    tmp.replace(path)
