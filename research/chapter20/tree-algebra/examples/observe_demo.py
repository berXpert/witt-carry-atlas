"""Reload a fitted encoder-decoder or inspect its compact projection ranks."""
import argparse
from dataclasses import asdict
from pathlib import Path

import torch
from wittrank import Config,LanguageModel
from wittalgebra.observe import load_projection,projection_layout


def save(m,names,alphabet,path):
    layout = {k:projection_layout(m.get_submodule(k)) for k in names}
    torch.save(dict(config=asdict(m.config),alphabet=alphabet,
                    state=m.state_dict(),layout=layout),path)


def load(path):
    record = torch.load(path,map_location="cpu",weights_only=True)
    state = record["state"]
    with torch.random.fork_rng(devices=[]):
        m = LanguageModel(Config(**record["config"]))
    for name,layout in record["layout"].items():
        prefix,attr = name.rsplit(".",1)
        tensors = {k[len(name)+1:]:v for k,v in state.items() if k.startswith(name+".")}
        setattr(m.get_submodule(prefix),attr,load_projection(tensors,layout))
    m.load_state_dict(state)
    return m.prepare(),record["alphabet"]


@torch.no_grad()
def demo(path,prompt):
    m,alphabet = load(path)
    if not 1<=len(prompt)<=m.config.context or set(prompt)-set(alphabet):
        raise ValueError("use 1 to 32 characters from "+repr(alphabet))
    x = torch.tensor([[alphabet.index(c) for c in prompt]])
    result = m.generate(x)
    print(sum(t.numel()*t.element_size() for t in m.state_dict().values()),"model bytes")
    print([t.size(0) for k,t in m.state_dict().items() if k.endswith(".down")],"ranks")
    print(repr(prompt+"".join(alphabet[i] for i in result[0].tolist())))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--prompt",default="What is thy name?")
    cli.add_argument("--path",default=Path(__file__).resolve().parents[1]/"dist/observe-35.pt")
    args = cli.parse_args()
    torch.set_num_threads(1)
    demo(args.path,args.prompt)
