"""Measure before comparing. The executable sees only the precursor word."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import check_output
import sys

root=Path(__file__).resolve().parent
words=[]
for line in (root.parent/"beyond10/expected.txt").read_text().splitlines():
    w,s,*_=line.split()
    if len(w)==15 and w.isdigit():
        words.append(w+("0211022" if s=="1" else "0122011"))
assert len(set(words))==len(words)==56

def measure(v):
    return check_output([sys.argv[1],v],text=True).strip()

with ThreadPoolExecutor(max_workers=int(sys.argv[2])) as pool:
    for row in pool.map(measure,words):
        print(row,flush=True)
