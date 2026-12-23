"""Verify the E34 ninth-level witnesses by two weighted and two unweighted symbols."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from density.verify import run

if __name__ == "__main__":
    run(27894039013, 27893802818, 9, 8, (17223, 11405))
