"""Learn representations from how operators and optimizers act."""
from .coordinates import CoordinateReport, discover_coordinates, metric_transform
from .homogeneous import CoordinateChange, reparameterize_mlp_
from .invariant import InvariantFamily, SharedInputs, fit_invariants, fit_shared_inputs
from .scratch import proportional_ranks, random_projection, build_factorized_nanochat

__version__ = "0.1.0"

__all__ = [
    "CoordinateReport", "discover_coordinates", "metric_transform",
    "CoordinateChange", "reparameterize_mlp_", "InvariantFamily", "SharedInputs",
    "fit_invariants", "fit_shared_inputs", "proportional_ranks", "random_projection",
    "build_factorized_nanochat",
]
