"""Discover hidden coordinate groups and fit trainable hierarchical projections."""
from .search import Hierarchy,discover,regroup,topologies
from .ordered import OrderedProjection,fit_ordered
from .activation import fit_active
from .sketch import OrderedTree,discover_axes,discover_order,discover_partition,fit_entries
from .attention import hierarchical_attention,route_model,score_count

__all__ = ["Hierarchy","discover","regroup","topologies","OrderedProjection","fit_ordered",
           "fit_active","OrderedTree","discover_axes","discover_order","discover_partition",
           "fit_entries","hierarchical_attention","route_model","score_count"]
__version__ = "0.1.0"
