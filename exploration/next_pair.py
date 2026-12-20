"""04d targets from the integer ghost recurrence, outside Lean."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ternary' / 'pairs'))
from ghost import responses, order


def pair(word, cutoff):
    a, y = list(responses(word, cutoff))[-2:]
    b = [(s - t) % 3 for s, t in zip(y, a)]
    d, e = order(a), order(b)
    if max(d, e) > cutoff:
        raise ValueError(f"Increase cutoff for {word}")
    return d, e, (1 if a[d] == 1 else -1), (1 if b[e] == 1 else -1)


if __name__ == "__main__":
    for parent, d, sign in [("10110", 26, -1), ("10220", 24, 1)]:
        for b in (1, 2):
            w = parent + str(b)
            got = pair(w, 36)
            if got != (d, 36, -1 if b == 1 else 1, sign):
                raise ValueError((w, got))
            print(w, got)
