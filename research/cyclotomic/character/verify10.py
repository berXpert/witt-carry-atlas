"""Verify the E34 tenth-level witnesses by two weighted and two unweighted symbols."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from density.verify import run

if __name__ == "__main__":
    run(2133912762001, 1600433065751, 10, 68, (22143, 8278))
