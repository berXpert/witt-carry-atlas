"""Discover and train implicit hierarchical linear operators."""
from .forward import ForwardPlan, reveal
from .symmetric import SymmetricTree
from .fit import ProductReport, fit_products
from .blind import blind_symmetric
from .entries import RankedTree, CompactTree, fit_ranked
from .peel import Peeled, peel
from .rewire import Rewire, compact_lm

__all__ = ["SymmetricTree", "ForwardPlan", "reveal", "ProductReport", "fit_products", "blind_symmetric",
           "RankedTree", "CompactTree", "fit_ranked", "Peeled", "peel", "Rewire", "compact_lm"]
__version__ = "0.1.0"
