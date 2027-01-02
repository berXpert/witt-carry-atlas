"""Automatic discovery of implicit integer matrices."""
from .discovery import Report, discover
from .model import Matrix

__all__ = ["discover", "Matrix", "Report"]
__version__ = "0.1.0"
