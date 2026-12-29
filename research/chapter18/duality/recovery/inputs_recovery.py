"""Rebuild D11 in representative-major order and check D10's input witnesses."""
import hashlib
import math
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, '../review11')
from generate import Pool, canon, q256, scan, silent
from invariant import raw


def raw_witness(source, target):
    src, dst = raw(source), raw(target)
    for face, offset in enumerate([782, 1268]):
        # Divide to align this face through head+674 inclusive.
        a = src[face].astype(np.int64)
        jac = a[offset:offset+153] * (offset + np.arange(153)) % 3
        assert jac[0]
        diff = (dst[face] - a)[offset+522:offset+675] % 3
        u = np.zeros(153, dtype=np.int64)
        for k in range(len(u)):
            u[k] = (diff[k] - u[:k] @ jac[k:0:-1]) * jac[0] % 3
        for i, origin in enumerate([1458, 2916]):
            end = [1457, 1943][i]
            # Directly expand t^n (1+t^522 u)^n including cube degrees.
            out = src[i][:end].astype(np.int64)
            power = np.array([1], dtype=np.int64)
            for h in range(1, 1 + (end-1)//522):
                power = np.convolve(power, u) % 3
                length = end - 522*h
                coeff = [math.comb(origin+j, h) % 3 for j in range(length)]
                out[522*h:] += np.convolve(src[i][:length]*coeff, power)[:length]
            defects = np.flatnonzero((out - dst[i][:end]) % 3) + origin
            assert defects.tolist() == ([] if face == i else [[2913, 2914], [4857, 4858]][i])


def states(data):
    lines = Path(data).read_text().splitlines()
    assert lines.pop() == 'fixed 967' and len(lines) == 3872
    words = silent(13)
    for i, line in enumerate(lines):
        z, w, a, b = line.split()
        assert int(z) == i//4 and w == words[i%4] and len(a) == len(b) == 972
    for w in range(4):
        raw_witness(lines[4*256+w], lines[4*257+w])
    print('raw and projected witnesses on all four suffixes')
    reps = [l for i, l in enumerate(lines) if q256(i//4) == i//4]
    with Pool(4) as pool:
        keys = pool.map(scan, reps, chunksize=8)
        rows = pool.map(canon, [v[:675] for _, _, v in keys], chunksize=8)
    assert all(a+b == 3 and v[0] == b for (a, b, _), v in zip(keys, rows))
    data = b''.join(rows)
    assert hashlib.sha256(data).hexdigest() == '3bbedacc79803d3b2a8181426d9f9322c349d55e814a46ef43737fb986a74a18'
    return np.frombuffer(data, dtype=np.uint8).reshape(1024, 675).astype(np.int32)
