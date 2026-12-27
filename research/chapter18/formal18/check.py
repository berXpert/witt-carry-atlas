"""Verify only the delayed first-response inputs remaining after Aux18."""
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

for prefix, order in (("", 3889), ("0", 3807)):
    word = prefix + "21111212211212"
    (a,) = check_output([sys.argv[1]], input=f"{word} 3889 1\n", text=True).split()
    assert len(a) == 3890
    assert a[:order] == "0" * order and a[order] == "2"
    assert all(a[i] == "0" for i in range(order, 3889) if i % 3)
    assert a[3889] == "2"
    print(word, "order", order, "leading 2 first-noncube 3889 2")
