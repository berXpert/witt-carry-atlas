"""Level ten unit ties. Sparse traversal, then progressive comparisons."""
from pathlib import Path
from runpy import run_path
from collections import Counter
import sys

root = Path(__file__).resolve().parents[1]
api = run_path(str(root/"support/check.py"))


def histories(w,A,B):
    if len(w)==21:
        if B[0]:
            yield w,B[0],api["first"](A,B)
        return
    for a in (1,2):
        for b in (1,2):
            yield from histories(w+str(a)+str(b),*api["step"](A,B,a,b))


if __name__=="__main__":
    counts = Counter()
    for c in (1,2):
        for w,s,j in histories(str(c),(3-c,),(c,)):
            counts[j] += 1
            if j is None:
                print(w,s)
    assert sum(counts.values())==1398784 and counts[None]==3028
    print("ties",sum(counts.values()),"silent",counts[None],file=sys.stderr)
