"""Compact, frozen Apple GPU inference for inferred coordinate orders."""
import copy
from torch import nn

from witttree.inference import MetalLM
from witttree.metal import pack
from .model import HierarchyLM
from .ordered import OrderedProjection


class PackedLM(MetalLM):
    """Replace only the internal projections, preserving the two index vectors."""
    def __init__(self,model,*,pad_ranks=False):
        nn.Module.__init__(self)
        if not isinstance(model,HierarchyLM):
            raise TypeError("expected HierarchyLM")
        self._model = copy.deepcopy(model).cpu().requires_grad_(False)
        for layer in list(self._model.modules()):
            if isinstance(layer,OrderedProjection):
                layer.tree = pack(layer.tree,pad_ranks=pad_ranks)
        self.eval()
        self._model.to("mps")
