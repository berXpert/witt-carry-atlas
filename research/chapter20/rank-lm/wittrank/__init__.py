"""Shared transformations and low-rank corrections for sequence modeling."""
from .model import Config, LanguageModel, Projection
from .compress import Allocation, calibrate
from .fit import fit, fit_model, error_floor
from .corpus import Corpus

__version__ = "0.1.0"
__all__ = ["Config","LanguageModel","Projection","Allocation","calibrate",
           "fit","fit_model","error_floor","Corpus"]
