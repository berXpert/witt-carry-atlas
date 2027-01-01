"""Create a frozen Transformer with compact, Metal-backed projections."""
import copy

import torch
from torch import nn

from .model import TreeLM, projections
from .metal import pack
from .recovery import RecoveredLM


class MetalLM(nn.Module):
    """Snapshot for float32 inference on Apple GPUs. No training or state export."""
    def __init__(self,model,*,pad_ranks=False):
        super().__init__()
        if not isinstance(model,(TreeLM,RecoveredLM)):
            raise TypeError("expected TreeLM or RecoveredLM (use TreeLM.from_flat for an earlier model)")
        self._model = copy.deepcopy(model).cpu()
        self._model.requires_grad_(False)
        for i,name,p in projections(self._model):
            setattr(self._model.layers[i],name,pack(p,pad_ranks=pad_ranks))
        # Cache the learned rotation on the CPU. Eval on the parent normally
        # clears this buffer, so always prepare after the mode change.
        self.eval()
        self._model.to("mps")

    def train(self,mode=True):
        if mode:
            raise RuntimeError("MetalLM is a frozen inference snapshot")
        if self.training:
            super().train(False)
            self._model.prepare()
        return self

    @torch.no_grad()
    def forward(self,src,prefix):
        return self._model(src,prefix)

    @torch.no_grad()
    def generate(self,src,steps=None):
        return self._model.generate(src,steps)
