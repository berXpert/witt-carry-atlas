"""Frozen rank-three points, in ascending order of d."""
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/"twistatlas"))
from points import parse, encode


def inputs():
    for row in (here/"points.txt").read_text().splitlines():
        d, pts = row.split(" ",1)
        yield int(d),parse(pts)


if __name__=="__main__":
    for d,pts in inputs():
        print(f"model({d},{encode(pts)});")
