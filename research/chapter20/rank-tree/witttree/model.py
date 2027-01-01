"""Adapter for the versioned wittrank encoder-decoder."""
import copy
from dataclasses import asdict, replace

import torch
from wittrank import LanguageModel,Config
from wittrank.model import Attention

from .projection import TreeProjection


def fields(layer):
    return ("qkv","out") if isinstance(layer,Attention) else ("expand","reduce")


def projections(model):
    for i,layer in enumerate(model.layers):
        for name in fields(layer):
            yield i,name,getattr(layer,name)


class TreeLM(LanguageModel):
    """Keep the earlier Transformer, data, QKV order and initialization."""
    def __init__(self,config,layout):
        if len(layout)!=5 or min(config.groups)<2:
            raise ValueError("supply one rank dictionary per grouped module")
        config = replace(config,rank=tuple(sum(row.values()) for row in layout))
        super().__init__(config)
        with torch.random.fork_rng(devices=[]),torch.no_grad():
            for j,name,p in projections(self):
                tree = TreeProjection(p.i,p.o,p.g,layout[j],parts=p.parts,bias=p.bias is not None)
                tree.blocks.copy_(p.blocks)
                if p.bias is not None:
                    tree.bias.copy_(p.bias)
                start = 0
                for k,edge in tree.edges.items():
                    h,r,_ = edge.down.shape
                    edge.down.copy_(p.down[start:start+r].reshape_as(edge.down)*h**.5)
                    start += r
                setattr(self.layers[j],name,tree)

    @property
    def layout(self):
        return tuple(getattr(layer,fields(layer)[0]).ranks for layer in self.layers)

    @classmethod
    @torch.no_grad()
    def from_flat(cls,source):
        """Exact import of a grouped wittrank.LanguageModel (including its Q)."""
        ranks = tuple(({1:r} if r else {}) for r in source.config.ranks)
        with torch.random.fork_rng(devices=[]):
            model = cls(source.config,ranks).to(source.source_pos)
        for key in ("tokens","norms","readout","source_pos","target_pos","raw"):
            setattr(model,key,copy.deepcopy(getattr(source,key)))
        for i,name,p in projections(source):
            t = getattr(model.layers[i],name)
            t.blocks.copy_(p.blocks)
            if p.bias is not None:
                t.bias.copy_(p.bias)
            if p.r:
                e = t.edges["1"]
                e.down[0].copy_(p.down)
                e.up[0].copy_(p.up.view_as(e.up[0]))
        return model.train(source.training)

    def save(self,path,alphabet):
        if len(alphabet)!=self.config.vocab:
            raise ValueError("incorrect alphabet")
        torch.save(dict(config=asdict(self.config),layout=self.layout,
                        alphabet=alphabet,state=self.state_dict()),path)

    @classmethod
    def load(cls,path):
        data = torch.load(path,map_location="cpu",weights_only=True)
        with torch.random.fork_rng(devices=[]):
            m = cls(Config(**data["config"]),data["layout"]).to(data["state"]["source_pos"])
        m.load_state_dict(data["state"])
        return m.prepare(),data["alphabet"]
