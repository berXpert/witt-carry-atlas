"""Compare independently generated trits with the archived inclusive rows."""
import csv
import hashlib
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

driver, table, folder, workers = sys.argv[1:]
out = Path(folder)
out.mkdir(exist_ok=True)
with open(table) as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
assert len(rows) == 20
assert {(int(d["a"]), int(d["b"]), int(d["center"])) for d in rows} == {
    (6*h-1, 6*(m-h)+3, c)
    for m in range(1, 5) for h in range(1, m+1) for c in (0, 1)
}

def replay(d):
    a, b, c, cap = (int(d[k]) for k in ("a", "b", "center", "inclusive_cap"))
    word = "1"*a + "2" + "1"*b + "2"
    assert d["word"] == word and cap == 16*3**((a+b)//2-1)
    start = time.monotonic()
    trits = subprocess.check_output([driver, word, str(c), str(cap)]).rstrip(b"\n")
    assert len(trits) == cap+1 and not trits.strip(b"012")
    path = out / f"{a}-{b}-{c}"
    path.write_bytes(trits)
    first = len(trits) - len(trits.lstrip(b"0"))
    sign = "+-"[trits[first]-49]
    digest = hashlib.sha256(trits).hexdigest()
    print(a, b, c, cap, first, sign, digest, round(time.monotonic()-start, 2), flush=True)
    assert (str(first), sign, digest) == (d["order"], d["sign"], d["sha256"])

with ThreadPoolExecutor(int(workers)) as pool:
    list(pool.map(replay, sorted(rows, key=lambda d: -abs(int(d["a"])-int(d["b"])-2))))
