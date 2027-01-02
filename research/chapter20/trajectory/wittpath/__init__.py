"""Discover and test compact execution representations for PyTorch."""
from .frames import (FramedProjection, PathChoice, discover, frame_model, install_,
                     materialize, rounded, scales, simulate)
from .selection import Selection, select_path
from .packing import Packed4, pack4
from .budget import BlockPlan, BlockProfile, allocate_blocks, fit_blocks
from .internal import InternalAdapter
from .stack import ProjectionStack, discover_stack_scale, rescale_stack_

__version__ = "0.1.0"
__all__ = ["FramedProjection","PathChoice","discover","frame_model","install_",
           "materialize","rounded","scales","simulate","Selection","select_path",
           "Packed4","pack4","BlockPlan","BlockProfile","allocate_blocks","fit_blocks",
           "InternalAdapter","ProjectionStack","discover_stack_scale","rescale_stack_"]
