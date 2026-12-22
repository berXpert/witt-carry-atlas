"""Check inclusive profiles, then find each first pairwise difference."""
from pathlib import Path
import sys

out = Path(sys.argv[1])
for m in range(1, 5):
    q, L = 3**(3*m+1), 3**m
    data = [(out / f"{6*h-1}-{6*(m-h)+3}-0").read_bytes() for h in range(1, m+1)]
    for h, early in enumerate(data, 1):
        centered = (out / f"{6*h-1}-{6*(m-h)+3}-1").read_bytes()
        assert centered == b"0"*(16*q//3)+b"1", (m, h)
        prefix = bytearray(b"0")*(5*q+6*L+1)
        for k, c in enumerate((-1, -1, 1, 1, 2*m-2+int(h > 1)), 2):
            prefix[5*q+k*L] += c%3
        assert early[:len(prefix)] == prefix, (m, h)
        print("profile", m, h, "through", len(prefix)-1, "endpoint", prefix[-1]-48)
        for j, late in enumerate(data[h:], h+1):
            k = next(i for i in range(5*q, len(early)) if early[i] != late[i])
            print("difference", m, h, j, k-5*q, (late[k]-early[k])%3)
            shift = 6*L if h == 1 else 2*L + 2*3**(m+2*h-1)
            assert (k-5*q, (late[k]-early[k])%3) == (shift, 1 if h == 1 else 2)
