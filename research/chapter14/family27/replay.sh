#!/bin/sh
set -eu
d=research/chapter14
out=$(mktemp -d)
trap 'rm -f "$out/rank" "$out/panel"; rmdir "$out"' EXIT
python3 -B "$d/rank27/check.py" > "$out/rank"
diff -u "$d/rank27/report.txt" "$out/rank"
python3 -B "$d/comparison27/check.py"
python3 -B "$d/family27/check.py" > "$out/panel"
diff -u "$d/family27/report.txt" "$out/panel"
python3 -B - <<'PY'
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

rank = run_path("research/chapter14/rank27/check.py")
audit = run_path("research/chapter14/family27/check.py")
for a in range(1,6):
    first = rank["classify"](a,6-a)
    last = {}
    for label,opts in audit["model"](a).items():
        outcomes = {ok for ok,_ in opts}
        key = tuple(bit=="1" for bit in label)
        last[key] = "one" if len(outcomes)==2 else "success" if True in outcomes else "failure"
    assert first == last
    print("First and last deletion agree for split",a,6-a,"on",len(first),"graphs")
PY
