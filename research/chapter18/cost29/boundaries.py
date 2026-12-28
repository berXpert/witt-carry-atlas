"""Repeat the midpoint check counting only hits at or beyond the first cutoff."""
from pathlib import Path

code=Path('middle.py').read_text().replace(
    '''Path('middle.inc').read_text()''',
    '''Path('middle.inc').read_text().replace('hist[100000*d+k]++;','if(k>=cut)hist[k]++;')''')
exec(code)
