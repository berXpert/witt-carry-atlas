"""Quick positive check of every recorded product witness with integer ghosts."""
from pathlib import Path
from subprocess import check_output
import sys

from audit import contacts


def main(driver):
    rows = {}
    for line in Path(__file__).with_name("audited.txt").read_text().splitlines():
        fields = line.split()
        if len(fields) == 8 and fields[0] in ("-1", "1"):
            rows.setdefault(fields[-1], set()).add(tuple(fields[:-1]))
    assert rows
    request = "".join(f"{word} 222 2\n" for word in rows)
    lines = check_output([driver], input=request, text=True).splitlines()
    assert len(lines) == len(rows)
    for (word, expected), line in zip(rows.items(), lines):
        A, B = (list(map(int, series)) for series in line.split())
        assert len(A) == len(B) == 223
        d = next(i for i, x in enumerate(A) if x)
        assert d in (63, 126, 189)
        observed = {tuple(map(str, result)) for result in contacts(A, B, d, 8*d//7, 6)}
        assert expected <= observed, word
    print("checked", len(rows), "witnesses and", sum(map(len, rows.values())), "records")


if __name__ == "__main__":
    if not __debug__:
        sys.exit("enable assertions")
    main(sys.argv[1])
