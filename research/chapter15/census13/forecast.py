"""Predictions from C15.16 and the Cycle 1 observations, before the k=13 test."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from derivative.check import predict

K = 13
CAP = 8*3**K


def forecasts():
    for h in range(1, K):
        p = predict(K, h)
        gap = {2: 10, 3: 4}.get(h, 16)
        assert p % 3 == 1 and p+gap <= CAP
        yield h, p, p+gap, gap, -1 if h in (1, 3) else 1, p//3


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    print('h p1 p2 gap ratio c1')
    for row in forecasts():
        print(*row)
