"""Shared multiscale operators, empirical execution planning and model fitting."""
from .uniform import Uniform, UniformReport, discover_uniform
from .nested import SharedBasis, Reduced, Reduction, reduce_family
from .planner import (Candidate, Record, Catalog, Plan, profile, select,
                      operator_candidate, operator_candidates, dense_candidates,
                      toeplitz_candidate, product_candidates, sequence_candidates)
from .sequence import compile_chain, profile_chain
from .training import fit_projections, Intervention, rebalance_projections_
from .metal import metal_available, prepare_nanochat

__version__ = "0.1.0"
