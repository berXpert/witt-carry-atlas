"""Compare the literal mixed tails with the archived cycle 28 census."""
import re
from pathlib import Path

here = Path(__file__).resolve().parent
lines = (here.parent / "lifts28/expected.txt").read_text().splitlines()
module = here.parents[2] / "lean/WittCarryAtlas/Binomial/Lift33.lean"
lean = module.read_text().split("def rows :", 1)[1].split("/--", 1)[0]
literal = [(s, label, tail.replace(",", "")) for s, label, tail in
           re.findall(r"\(([12]), ([01]), \[([012,]+)\]\)", lean)]
expected = []
for s in "12":
    indices = [i for i, line in enumerate(lines) if line.startswith(s + "110000 ")]
    assert len(indices) == 1
    i = indices[0]
    assert lines[i].split()[1:] == [
        "single", "1134=1,1206=2,1218=2,1224=1,1270=1,1286=1,1288=2"]
    for label in (0, 1):
        count, word, *tails = lines[i + label + 1].split()
        assert count == ("9", "1")[label]
        assert len(tails) == len(set(tails)) == 6
        assert all(re.fullmatch("[012]{27}", tail) for tail in tails)
        expected.extend((s, str(label), tail) for tail in tails)
        print(s + "110000", label, count, word, len(tails))
assert literal == expected and len(literal) == 24
print("24 parent tails match in census order")
