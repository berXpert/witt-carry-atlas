"""Optional independent wider replay using the integrated Chapter 20 GMP census."""
import subprocess
import sys
from time import perf_counter

import numpy as np

from wittbasis import partner_rank
from examples.chapter import table


def source(path, m):
    data = subprocess.check_output([path,"1",str(m)], text=True).splitlines()
    assert data[0].startswith("- ") and data[2].startswith("1 ")
    d,e = np.fromstring(data[0][2:],dtype=np.int64,sep=" ").reshape(-1,2).T
    D,E = np.fromstring(data[2][2:],dtype=np.int64,sep=" ").reshape(-1,2).T
    assert len(d) == len(D) == 3**m
    return (d*E == e*D).astype(np.uint8)


if __name__ == "__main__":
    for m in range(1, int(sys.argv[2])+1):
        start = perf_counter()
        bits = source(sys.argv[1], m)
        if 4 <= m <= 8:
            np.testing.assert_array_equal(bits,table(len(bits)))
        print(m,len(bits),int(bits.sum()),partner_rank(bits, details=True),round(perf_counter()-start,3),flush=True)
