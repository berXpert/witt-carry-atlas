"""Recover graded cross similarities even when one side lacks some leaves."""
from .tree import MAX_ROWS, Tree


def fit(n, get):
    """Adaptive path splitting with terminal records allowed on internal nodes.

    Given a row r, choose a column c maximizing a = A[r,c]. Measure both
    the row and the column. Partition each side by its meeting level on the
    r-c path, clipping levels above a. Across different buckets the lesser
    level is the answer. In the top bucket r has constant score a, so it
    can be retired. Retire c too if no row meets it higher. Each one-sided
    bucket can be attached directly since no cross pair remains inside.
    """
    if n < 1 or n > MAX_ROWS:
        return None
    budget = 6*n*max(1, (n-1).bit_length())
    left, right = [-1]*n, [-1]*n
    parent, score = [], []
    ids = list(range(n))
    tasks = [(ids, ids, -1)]
    while tasks:
        rows, cols, p = tasks.pop()
        budget -= len(rows) + len(cols) - 1
        if budget < 0:
            return None
        r = rows[0]
        cb = {}
        for j in cols:
            cb.setdefault(get(r, j), []).append(j)
        a = max(cb)
        c = cb[a][0]
        rb = {}
        retire_col = True
        for i in rows[1:]:
            x = get(i, c)
            if x > a:
                retire_col = False
            rb.setdefault(min(x, a), []).append(i)
        for x in sorted(cb.keys() | rb.keys()):
            if p >= 0 and x < score[p]:
                return None
            if p < 0 or score[p] != x:
                parent.append(p)
                score.append(x)
                p = len(score)-1
            u, v = rb.get(x, []), cb.get(x, [])
            if x == a:
                left[r] = p
                if retire_col:
                    right[c] = p
                    v = v[1:]
            if u and v:
                tasks.append((u, v, p))
            else:
                for i in u:
                    left[i] = p
                for j in v:
                    right[j] = p
    return Tree(tuple(left), tuple(right), tuple(parent), tuple(score))
