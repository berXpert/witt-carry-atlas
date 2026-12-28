"""Repeat midpoint checks counting hits from the first cutoff onwards."""
from pathlib import Path
exec(Path('middle.py').read_text().replace("Path('middle.inc').read_text()",
    """Path('middle.inc').read_text().replace('if(k>100000)', 'if(k<cut)return; if(k>100000)')"""))
