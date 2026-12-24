"""Independent level-32 symbol replay for the record Hesse witness."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "generaltransport"))
from verify import check, solve


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable Python assertions")
    table = solve()
    for n in (10, 11):
        check(1, [(11, -1), (4967, 1), (3070547, 1)], n, table)
