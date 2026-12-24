"""Frozen point inputs. Extract rational points only, ignoring analytic columns."""
import json
import re
from fractions import Fraction as Q
from pathlib import Path

here = Path(__file__).resolve().parent
cyclo = here.parent
signed = cyclo.parent / "signed"


def parse(raw):
    pairs = json.loads(re.sub(r"-?\d+(?:/\d+)?", r'"\g<0>"', raw))
    return [tuple(map(Q,p)) for p in pairs]


def inputs():
    records = {}
    for source, count in (("quartic", 38), ("unit-tests", 36)):
        rows = (signed / source / "replay.txt").read_text().splitlines()
        assert sum(line.startswith("[") for line in rows) == count
        for line in rows:
            if line.startswith("["):
                d = int(line[1:].split(",", 1)[0])
                pts = parse("[[" + line.split("] [[")[1])
                assert d not in records and len(pts) == 2
                records[d] = (source, pts)
    for d, pts in {1:[],10:[],58:[],82:[],5:[[-4,6]],7:[[25,120]]}.items():
        records[d] = ("controls", parse(str(pts)))
    for line in (cyclo / "universal/fresh.txt").read_text().splitlines()[:6]:
        d = int(line[1:].split(",", 1)[0])
        records[d] = ("universal", parse("[" + line.split("], [",1)[1][:-1]))
    records[2329] = ("new", parse("[[-272,38148],[2873,90168]]"))
    records[3026] = ("new", parse("[[5202,305184],[12274,1317840]]"))
    assert len(records) == 88
    return dict(sorted(records.items()))


def encode(pts):
    return "[" + ",".join(f"[{x},{y}]" for x,y in pts) + "]"


if __name__ == "__main__":
    for d, (_, pts) in inputs().items():
        print(f"model({d},{encode(pts)});")
