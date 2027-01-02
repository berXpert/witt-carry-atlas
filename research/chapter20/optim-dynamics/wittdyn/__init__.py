"""Execution policies for optimizer-sensitive factorized learning."""
from .frame import MomentFrame, discover_frame
from .stream import StreamAdamW, discover_program
from .partition import partition_adamw, fused_probe
from .precision_error import packed_weight_error
from .lazy import LazyEmbeddings
from .depend import RowProgram, dependency_plan, calibrate_suffix
from .precision import integer_training, integer_forward

__all__ = [
    "StreamAdamW", "discover_program", "MomentFrame", "discover_frame",
    "partition_adamw", "fused_probe", "packed_weight_error",
    "LazyEmbeddings", "RowProgram", "dependency_plan", "calibrate_suffix",
    "integer_training", "integer_forward",
]
