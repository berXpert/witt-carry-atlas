"""Discover compact Fourier, contrast and learned tensor eigenbases."""
from .api import discover, from_model, from_table
from .cycles import Cyclic
from .levels import Levels
from .probe import Probe, probe
from .rotations import RotationPlan
from .rank import partner_rank

__all__ = ["discover", "from_model", "from_table", "probe", "Probe",
           "Cyclic", "Levels", "RotationPlan", "partner_rank"]
__version__ = "0.1.0"
