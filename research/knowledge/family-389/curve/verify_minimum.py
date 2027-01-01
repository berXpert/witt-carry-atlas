"""Exact minimum hitting set of extension-degree layer fingerprints in spectra.json."""
import itertools, json
from pathlib import Path
records=json.loads(Path(__file__).with_name("spectra.json").read_text())["records"]
masks={}
assert len(records)==81
for a,b in itertools.combinations(records,2):
    mask=frozenset(i+1 for i,(h1,h2) in enumerate(zip(a["hist"],b["hist"])) if h1!=h2)
    assert mask
    masks.setdefault(mask,(a["i"],b["i"]))
minimal=sorted((s for s in masks if not any(t<s for t in masks)),key=lambda s:(len(s),sorted(s)))
assert len(minimal)==7
for s in minimal: print(sorted(s),masks[s])
for k in range(1,20):
    found=[s for s in itertools.combinations(range(1,20),k) if all(set(s)&c for c in minimal)]
    if found: break
assert found==[(5,10,13,16,18,19),(10,11,13,16,18,19),(10,13,15,16,18,19)]
print("PASS:",k,"minimum field readings; exactly three schedules",found)
