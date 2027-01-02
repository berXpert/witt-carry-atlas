"""Direct computations with discovered hierarchical operators."""
from .tree import Tree, snapshot
from .factor import Factorization, factorize
from .algebra import Composition, Compression, compose, multiply, inverse, compress
from .iterative import IterativeResult, pcg, refine
from .algebra import inverse_diagonal
from .local import BlockProduct, block_product
from .noisy import fit_noisy_ranked
from .observe import (IOMoments, RegressionPath, IOProjection, capture_io, allocate_ranks,
                      sensitivity_costs, project_layers, projection_layout, load_projection)

__version__ = "0.1.0"
