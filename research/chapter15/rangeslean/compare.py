"""Cross-check Lean's normalized expression against the integer recurrence."""
from pathlib import Path
import sys

chapter = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(chapter))
from derivative.check import predict


def main():
    count = 0
    for k in range(2, 101):
        for h in range(1, k):
            got = list(map(int, sys.stdin.readline().split()))
            expected = [k, h, predict(k, h), 1]
            if got != expected:
                raise ValueError((got, expected))
            count += 1
    if sys.stdin.read():
        raise ValueError('unexpected trailing data')
    print(f"Lean formula agrees with the integer recurrence on {count} placements.")


if __name__ == '__main__':
    main()
