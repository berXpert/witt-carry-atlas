"""Optional read-only cross-check against a trusted local copy of Chapter 16 ranks.py."""
import hashlib
from pathlib import Path
from types import ModuleType


def wide_cube(f, modulus, limit):
    assert len(f)**2 * modulus**3 < 2**96
    x = int.from_bytes(b''.join(v.to_bytes(12, 'little') for v in f), 'little')
    data = (x**3).to_bytes(12*(3*len(f)-2), 'little')
    return [int.from_bytes(data[i:i+12], 'little') % modulus
            for i in range(0, min(len(data), 12*limit), 12)]


def compare(path, A, n):
    source = Path(path).read_bytes()
    blob = b'blob %d\0' % len(source) + source
    assert hashlib.sha1(blob).hexdigest() == 'cb17b4e86c58398e7e036ea29ce98b345a46f5c1'
    module = ModuleType('chapter16_reference')
    exec(compile(source, str(path), 'exec'), module.__dict__)
    if n == 7:
        # Only the in-memory packing width changes, as the original guard requires.
        module.cube = wide_cube
    assert b''.join(module.responses(n)) == A.T.tobytes()
    print('Matched all coefficients', n, 'digits', '96-bit packing' if n == 7 else 'original')
