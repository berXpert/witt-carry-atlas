"""Cross-check the old centered evaluator on its two overflow witnesses."""
from pathlib import Path
import subprocess
import sys

reference, driver, source = sys.argv[1:]
sys.path.insert(0, str(Path(source).resolve()))
from check import schoolbook

for word in ("2"+"0"*27, "1120"*7):
    for cap in (64, 19685):
        rows = subprocess.check_output([reference], input=f"{word} {cap}\n".encode()).split()
        assert len(rows) == 4 and all(len(row) == cap+1 for row in rows)
        for c in (0, 1):
            direct = subprocess.check_output([driver, word, str(c), str(cap)]).strip()
            assert rows[2*c] == direct
            if cap == 64:
                a = schoolbook(word, c, cap)
                a0 = schoolbook(word+"0", c, cap)
                b = [(x-y)%3 for x, y in zip(a0, a)]
                assert rows[2*c:2*c+2] == [bytes(v+48 for v in r) for r in (a, b)]
        print(word, cap, "both centers passed")
