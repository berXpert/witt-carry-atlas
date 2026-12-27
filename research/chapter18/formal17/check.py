"""Check the short input hypotheses, independently of the Lean deductions."""
import subprocess
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

for prefix, order in (("", 3889), ("0", 3807)):
    word = prefix + "21111212211212"
    cap = 3 * order + 2431
    raw = subprocess.check_output([sys.argv[1]], text=True,
                                  input=f"{word} {cap} 3\n")
    first, _, aux = raw.split()
    assert len(first) == len(aux) == cap + 1
    assert first[:order] == "0" * order and first[order] == "2"
    assert all(first[i] == "0" for i in range(3889) if i % 3)
    assert first[3889] == "2"
    assert all(aux[i] == "0" for i in range(cap + 1) if i % 3)
    print(word, "order", order, "leading 2 first-noncube 3889 2",
          "aux cube through", cap, "inner", 11179 + 3 * order,
          "terminal", 89911 + 3 * order)
