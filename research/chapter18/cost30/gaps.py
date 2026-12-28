"""Combine the plus scan (9d) and its eight unprefixed extensions (d)."""
from pathlib import Path


def histograms(name):
    bins = {}
    for line in Path(name).read_text().splitlines():
        key, value, *_ = line.split()
        if key.isdigit():
            bins[int(key)] = int(value)
        elif key == "count":
            assert sum(bins.values()) == int(value)
            yield bins
            bins = {}
    assert not bins


control, total = histograms("expected.txt")
extra, repeat = histograms("extra.txt")
assert extra == repeat and min(extra) > 0
assert control[0] == total.pop(0) == sum(extra.values()) == 8
assert max(total) == 295245
for d, count in extra.items():
    total[9*d] = total.get(9*d, 0) + count
assert sum(total.values()) == 4213768
assert max(total) == 334611 < 43046721
print(sum(total.values()), "tests, largest gap", max(total))
