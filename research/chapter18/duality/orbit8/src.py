"""Use modules only from the integrated D5-D7 calculation."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/name) for name in ('orbit5','orbit7','review7')]
if not __debug__:
    raise RuntimeError('enable assertions')
