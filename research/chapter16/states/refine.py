"""Refine only branches where both sides hit the previous cutoff."""
from bench import census, panel, test, neg, resolve, coefficients, Path, sys


def unresolved(rows, seeds, n):
    return {w: row for w, row in rows.items()
            if all(b and m is None for b, _, m in
                   (resolve(x, seeds, n) for x in (w, neg(w))))}


if __name__ == '__main__':
    rows = {13: census(Path(sys.argv[1]), 13), 17: panel()}
    print('length seed pairs off match failure open failures_in_open')
    for n in (9, 11, 13):
        targets = {w[:n] for t in rows.values() for w in t}
        seeds = {w: row for w, *row in coefficients(n, targets)}
        for k, t in rows.items():
            if k <= n or not t:
                continue
            print(k, n, len(t)//2, *test(t, n, seeds), flush=True)
            rows[k] = unresolved(t, seeds, n) if k > n+2 else {}
