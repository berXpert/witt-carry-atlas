"""Check a deep or length-16 export directly, using only the standard library.

This script imports no graph builder. Its input is the JSON produced with
--export by deeper.py or bands.py. It verifies the reduction *from the given
block table* to digit and mask languages. The validity of the blocks as
arithmetic rules remains a separate hypothesis.
"""

import argparse
import json
from collections import deque
from pathlib import Path


def compile_blocks(blocks):
    """Split sets of pending words by digit and share identical suffix rules."""
    count = len(blocks)
    rows = [None] * count
    intern = {}

    def split(rules):
        partial = [[], [], []]
        done = [set(), set(), set()]
        for word, targets in rules:
            assert word and word[0] in "012"
            a = int(word[0])
            if len(word) > 1:
                partial[a].append((word[1:], targets))
            else:
                assert targets and all(0 <= t < count for t in targets)
                done[a].update(targets)
        for a, tails in enumerate(partial):
            if tails:
                key = split(tails)
                if key not in intern:
                    intern[key] = len(rows)
                    rows.append(key)
                done[a].add(intern[key])
        assert any(done)
        return tuple(tuple(sorted(t)) for t in done)

    for b, row in enumerate(blocks):
        rows[b] = split(row.items())
    return rows


def check(table, start, successor):
    """Traverse both descriptions in lockstep, comparing every next letter."""
    queue = deque([(start, 0)])
    reached = {start: 0}
    while queue:
        left, right = queue.popleft()
        for digit, target in enumerate(table[right]):
            choices = successor(left, digit)
            assert (target == -1) == (not choices), (right, digit, target)
            if choices:
                if choices not in reached:
                    reached[choices] = target
                    queue.append((choices, target))
                # A minimized state must depend only on the residual language.
                assert reached[choices] == target
    assert set(reached.values()) == set(range(len(table)))
    return len(reached)


def verify(data):
    assert data["entry"] == 0 and data["forbidden"] == -1
    blocks = data["blocks"]
    assert len(blocks) == len(data["labels"])
    d, m = data["digits"], data["masks"]
    assert all(len(r) == 3 and max(r) >= 0 for r in d)
    assert all(len(r) == 2 for r in m)
    rules = compile_blocks(blocks)

    def advance(states, digit):
        return frozenset(t for s in states for t in rules[s][digit])

    def all_signs(states, label):
        choices = (1, 2) if label else (0,)
        result = frozenset(d[s][a] for s in states for a in choices)
        return None if -1 in result else result

    start = frozenset([0])
    print("digit subsets checked after sharing suffixes", check(d, start, advance))
    print("mask subsets checked", check(m, start, all_signs))
    print("all transitions agree in", len(d), "digit and", len(m), "mask states")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    verify(json.loads(parser.parse_args().table.read_bytes()))
