"""Check the fresh projections and compare all streamed rows with the archive."""
from contextlib import redirect_stdout
from io import StringIO
from json import loads
from pathlib import Path
from runpy import run_path
from sys import argv

from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 192
root = Path(__file__).resolve().parents[1]
rows, samples, timings, prefixes, params = [], [], [], [], []
for line in Path(argv[1]).read_text().splitlines():
    label, payload = line.split(" ",1)
    if label == "prefix":
        prefixes.append(tuple(map(int,payload.split())))
    else:
        {"sample":samples,"timing":timings,"parameters":params,
         "control":rows}[label].append(loads(payload))
M, J, W, K = params[0]
assert (M,J,K) == (8533889103720620666,14606410497,1183119250257)
assert len(params) == 1 and W < 2**128*(-2*arb.pi()/arb(M).sqrt()).exp() < W+1
assert prefixes == [(m,32768) for m in (M,602329208,232530200)]
assert len(samples) == 5
for j,(lo,hi,calls,gen,acc) in enumerate(samples,1):
    assert hi == K*j//5 and lo == hi-32767 and min(calls,gen,acc)>0
    print("block end, trace calls, generation ms, accumulation ms x20",hi,calls,gen,acc)
assert [(t[0],t[1]) for t in timings] == [(602329208,81*98170),(232530200,243*60996)]
for t in timings:
    print("control M, length, trace calls, generation ms, accumulation ms",*t)

# Reuse the C14.88 Arb projection with the new accumulators as inputs.
with redirect_stdout(StringIO()):
    prior = run_path(str(root/"family3/moment.py"))
assert len(rows)==4
trits = []
for row in rows:
    level = row[0]
    trits.append(prior["control"](*row,*prior["models"][level],prior["targets"][level]))
assert trits == [1,1,2,0]
assert rows == prior["records"][2:]
print("All streamed accumulator entries match the four archived rows.")
# Samples cover 32768 indices including multiples of 3, so normalize by
# index range rather than the count of nonzero residue classes.
gen_days = sum(s[3] for s in samples)*K/(5*32768*86400000)
acc_days = sum(s[4] for s in samples)*(K+K//3)/(20*5*32768*86400000)
print(f"Projected single-process days: generation {gen_days:.1f}, accumulation {acc_days:.1f}")
