"""Independent search for failures of the d > e zero predictions.

Run with Python 3.10+ from any directory. The graph selects candidates only.
Recompute all three terminal coordinates, increasing precision on overflow.
"""
from collections import Counter, deque
from pathlib import Path
import sys

PAIRS = Path(__file__).resolve().parents[2] / "ternary" / "pairs"
sys.path.insert(0, str(PAIRS))
from ghost import order, responses


def candidates(graph):
    # Shortest representative for each graph state, then all short paths.
    reps = {0: ""}
    queue = deque([0])
    while queue:
        i = queue.popleft()
        for digit, j in enumerate(graph[i][2:]):
            if j not in reps:
                reps[j] = reps[i] + str(digit)
                queue.append(j)
    assert len(reps) == len(graph)
    for i, word in reps.items():
        if graph[i][0] > graph[i][1]:
            yield "representative", word, i
    paths = [("", 0)]
    for length in range(1, 10):
        paths = [(word + str(digit), j) for word, i in paths
                 for digit, j in enumerate(graph[i][2:])]
        for word, i in paths:
            d, e = graph[i][:2]
            assert min(d, e) <= 243
            if d > e:
                yield "short path", word, i


def test(word, state, graph):
    D, E, zero, *_ = graph[state]
    cutoff = D + 2 * E
    while True:
        a, u, v = list(responses(word + "0", cutoff))[-3:]
        b = [(x - y) % 3 for x, y in zip(u, a)]
        z = [(x - y) % 3 for x, y in zip(v, u)]
        d, e = order(a), order(b)
        assert (min(244, d), min(244, e)) == (D, E)
        if d + 2 * e <= cutoff:
            break
        cutoff *= 2
    k = d + 2 * e
    assert graph[zero][:2] == (min(order(u), 244), min(order(z), 244))
    if (order(u), order(z), z[k]) != (e, k, -a[d] % 3):
        raise ValueError((word, d, e, order(u), order(z), z[k], a[d]))
    return k


if __name__ == "__main__":
    graph = [tuple(map(int, s.split())) for s in (PAIRS / "pairs243.txt").read_text().splitlines()]
    counts, results = Counter(), {}
    for kind, word, i in candidates(graph):
        if word not in results:
            results[word] = test(word, i, graph)
        k = results[word]
        label = "d overflow" if graph[i][0] == 244 else "child overflow" if k > 243 else "in range"
        counts[kind, label] += 1
    print(counts)
    print(len(results), "distinct words checked, maximum predicted degree", max(results.values()))
