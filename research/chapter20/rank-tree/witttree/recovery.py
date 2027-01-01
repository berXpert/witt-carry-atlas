"""Checkpoints for fitted models with independently ranked projections."""
import copy
from dataclasses import asdict, replace

import torch
from wittrank import Config, LanguageModel

from .fit import TreeSVD
from .model import projections
from .projection import TreeProjection, levels


class RecoveredLM(LanguageModel):
    """A fitted LanguageModel with one rank layout per projection."""

    def __init__(self,config,layout):
        if config.rotation!=1 or min(config.groups)<2:
            raise ValueError("expected grouped projections in the original coordinates")
        super().__init__(config)
        for i,name,prev in projections(self):
            ranks = layout[f"{i}.{name}"]
            if sum(ranks.values())!=config.ranks[i]:
                raise ValueError("rank schedule disagrees with the model configuration")
            new = TreeProjection(prev.i,prev.o,prev.g,ranks,parts=prev.parts,
                                 bias=prev.bias is not None)
            setattr(self.layers[i],name,new)

    @property
    def layout(self):
        return {f"{i}.{name}":p.ranks for i,name,p in projections(self)}

    @classmethod
    @torch.no_grad()
    def from_dense(cls,dense,groups,budgets,*,even=False):
        """Project a dense checkpoint using separate rank choices for all weights."""
        if max(dense.config.groups)!=1:
            raise ValueError("expected a dense source")
        config = replace(dense.config,groups=tuple(groups),rank=tuple(budgets),rotation=1)
        fitted,layout = {},{}
        for i,name,p in projections(dense):
            profile = TreeSVD(p.matrix(),groups[i],parts=p.parts)
            r = budgets[i]
            if even:
                hs = levels(groups[i])
                q,t = divmod(r,len(hs))
                r = {h:q+int(j<t) for j,h in enumerate(hs)}
            layer = profile.project(r)
            if p.bias is not None:
                layer.bias = copy.deepcopy(p.bias)
            fitted[i,name] = layer
            layout[f"{i}.{name}"] = layer.ranks
        with torch.random.fork_rng(devices=[]):
            m = cls(config,layout).to(dense.source_pos)
        for key in ("tokens","norms","readout","source_pos","target_pos"):
            setattr(m,key,copy.deepcopy(getattr(dense,key)))
        for (i,name),layer in fitted.items():
            setattr(m.layers[i],name,layer)
        return m.prepare()

    def save(self,path,alphabet):
        if len(alphabet)!=self.config.vocab:
            raise ValueError("incorrect alphabet")
        torch.save(dict(config=asdict(self.config),layout=self.layout,
                        alphabet=alphabet,state=self.state_dict()),path)

    @classmethod
    def load(cls,path):
        data = torch.load(path,map_location="cpu",weights_only=True)
        with torch.random.fork_rng(devices=[]):
            model = cls(Config(**data["config"]),data["layout"]).to(data["state"]["source_pos"])
        model.load_state_dict(data["state"])
        return model.prepare(),data["alphabet"]
