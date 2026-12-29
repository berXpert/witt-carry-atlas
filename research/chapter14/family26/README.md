# C14.180 · Fresh test and a sharp witness radius

The [protocol](PLAN.md) at `03c63fe` preceded scoring, from fetched base `1b3f59581c2189e2aa73400ba966b4a021628b6a`. **The symmetric test passed** with $\sum(4-D)=108$ on 216 order-four rows. Its mean bound was $7/2$ against exactly $11/6$ lines. The new radius and six-coordinate comparisons below are exploratory.

## Frozen comparison

Follow [C14.176](../family25/README.md#frozen-comparison) with $n\equiv11\bmod12$, the last unused unit class. The [checker](../family25/check.py) enumerates the same coprime fractions in reverse variable order, verifies disjointness from classes 1, 7 and 5, checks the recorded products and compares Pfaffians to full-matrix nullities. [PARI](../family23/panel.gp) checks primality, both section omissions and ranks. The marked restriction must be invertible and the window $[37,997]$ simple, positive and even. Delete the least eligible prime on each side and use [C14.172 ordering and scaling](../family24/entries.gp). Every fraction has weight one.

| X | Eligible | Scored | Order four | Invertible | Zero | Exact lines | Sum D | Margin |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8000 | 251 | 39 | 9 | 5 | 0 | 16 | 28 | 8 |
| 16000 | 973 | 161 | 40 | 26 | 1 | 92 | 152 | 8 |
| 32000 | 3903 | 660 | 167 | 95 | 0 | 288 | 576 | 92 |
| Total | 5127 | 860 | 216 | 126 | 1 | 396 | 756 | 108 |

The [report](report.csv) includes all exclusions, windows, splits and joint groups. The margins by A/B residual split from 1/5 through 5/1 are $0,56,72,-28,8$. The test does not succeed uniformly by split. The counts with zero through three active matchings are $34,83,82,17$. Exactly one zero matrix, at $220404/19043$, contributes 40 lines. The other 89 singular matrices contribute four each. There are no unresolved rows, hence no loss at the preregistered worst case of 36 per unresolved candidate. Three such losses would erase the strict margin.

The two older margins are $1/5$ and $-14/5$, giving bounds $1079/270$ and $547/135$. Only the first clears four. The [refitted optimum](sharp.txt) is 568 total lines for both rational and integer tables, and at least 83 single-matching rows are forced by the four-position marginals.

## Exploratory witness threshold

Use the maximum total variation $\delta$ and A and B views of [C14.178](../rank26/README.md). Its radii for the frozen bound and actual mean are $5/297$ and $25/1377$. For **existence of an invertible row** alone the sharp radius is larger, $32/297$. We allow arbitrary signs in an abstract distribution of alternating four-by-four ternary matrices.

Define $R$ as the average score on the three A views plus the average on the twelve B views. A labels sort the two whole-pair occupancies. B labels give the whole-pair occupancy then the total on the singles. Use these scores, zero elsewhere.

| Type | Labels | Score |
|---|---|---:|
| A | 00, 02, 12 | 8 |
| A | 11 | 1 |
| B | 01, 11, 20 | 14 |
| B | 02, 22 | 8 |

For support size $s$ and active matching count $h$, the three pair occupancies consist of $h$ twos, $s-2h$ ones and $3-s+h$ zeros. Averaging gives $R=8$ for $h\ne1$ except at $s=1$ where $R=22/3$. For $h=1$ the values at $s=2,3,4$ are $22,16,73/6$. The independent reference mean is $7560/729=280/27$. The two score ranges give

$$
280/27-22\delta\ \le\ \mathbb E R\ \le\ 8+14\Pr(h=1).
$$

Thus $\delta<32/297$ forces a single matching with positive probability. That matching makes cancellation impossible. At equality distribute the following **class totals** uniformly within each class, dividing by 297.

| $(s,h)$ | (0,0) | (2,0) | (3,0) | (4,2) | (5,2) | (6,3) |
|---|---:|---:|---:|---:|---:|---:|
| Units | 1 | 80 | 32 | 24 | 152 | 8 |

Every labeled view has distance $32/297$ by projection. No support has $h=1$, so one can make all Pfaffians zero by the [C14.176 sign choices](../family25/README.md#exploratory-results). This proves sharpness. We found the weights by maximizing the minimum A/B overlap with the reference among mixtures with $h\ne1$. The [exact check](diagnostic.py) needs only the displayed certificate.

## What the finite comparisons show

* [Four panels](diagnostic.txt) together have $\delta=1297/21087<32/297$, though the fresh panel alone has $37/324>32/297$. Directly $\sum R=8072$ forces at least $\lceil(8072-8\cdot781)/14\rceil=131$ single matches among 781 rows. There are 315. The C14.178 majorant $G$ totals 751 on the fresh panel.
* [Before section deletion](support.txt), the [C14.179 graph test](../comparison26/README.md) raises the fresh count from 83 canonical unique matchings to [112 certified rows](graph.txt) out of 126 invertible. Five-cliques add no further rows here. The four panels give 419 certified out of 494 invertible, with 75 successes still ambiguous from support alone.

The boxes have fixed windows. These comparisons give no estimate on the occurrence of order four or its conditional zero laws at unbounded minimum weight.

From the repository root run `sh research/chapter14/family26/check.sh "$(command -v gp)"` using PARI/GP 2.19.1 and Python 3.9+. It replays the [panel](panel.txt), [entries](entries.txt), support matrices and all comparisons.
