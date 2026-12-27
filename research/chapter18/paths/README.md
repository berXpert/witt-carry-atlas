# Two complete directed spectra

Base `ae86302543d980a95cfce6f4533d59d9aa9d82b0` · [Predictions](prediction.md)
at `4ee0960` and `e9acfdf` · [Earlier sample](../comparison/README.md)

**Research argument with finite calculations.** Start at any tie T
of orders $(6D,12D)$ at either listed scale. Append `0211022` if
the leading sign of B is positive, otherwise `0122011`. Finish with
0011 or 0022. For either ending the complete matching spectrum is

| D | Initial orders | Final orders | Possible J |
|---:|---|---|---|
| 9 | (54,108) | (10206,11664) | 216, 234, 240 |
| 27 | (162,324) | (30618,34992) | 648, 702, 720, 726 |

There is no length cutoff on T. This settles the directed question
at two scales only. It uses the [archived graph](../spectra/README.md),
[prior safety proof](../minimum/README.md) and the
[directed transfer](../next/README.md). These ties are safe since
$12D<864$, and the strict second-order inequality after a safe zero
forces a unit ending. Orient by the sign of B, then put
$g=A(T0)$ and $E=B(T)-A(T)^2$ in those signs.

## What must be read?

In both runs the first term of $H=E^3+g^7+g^5E$ occurs in
$[42D,45D)$. This also verifies $o(E)\ge14D$, since otherwise
the cube alone leads earlier. Hence the windows of the
[Lean transfer](../formal5/README.md) follow from the directed
calculation in 18.12. In its notation $N=g^4E+O(39)$ gives
$U=1-g^3+g^4+g^2E+O(27)$ and $gV=g-g^2-E+O(15)$.
Consequently $J=o(H)-18D$. The coefficient after dividing the
matching residual by its leading B sign is
$-\operatorname{lc}(H)\operatorname{lc}(g)$.

Through $45D-1$ the cube needs E through $15D-1$. The seventh
power needs g through $9D-1$. In the mixed term the same cutoffs
suffice because $o(E)>12D$. Both data therefore follow from A
through $9D-1$ and B through $15D-1$ at T.

### Depth 54 and vertex 397

[scan.py](scan.py) uses the [full finite rows](../spectra/audit.py)
through 134. Pair the vertex with every byte of the row state and
follow every digit that can still reach one of the eleven targets.
The queue empties after 6,940 states on 185 vertices, including
1,768 terminal states. Lossless compression preserves the key.
The [rows](expected.txt) give vertex, trigger digit, J, normalized
coefficient and example. An unresolved comparison would print 243
with coefficient zero. None occurred.

At vertex 397 only, retain g through $54+r$ and E through $126+h$.
Grouping every terminal row by these two strings gives exactly two
minimal sufficient pairs for J and likewise for J with coefficient,
among $0\le r\le24$, $0\le h\le8$.

| r | h | Absolute inclusive degrees |
|---:|---:|---|
| 18 | 6 | 72 and 132 |
| 24 | 0 | 78 and 126 |

The first pair trades six readings of g for six of E.
For example `2121122` and `2211112` agree through $(71,132)$
but give 240 and 234. The [earlier controls](../comparison/README.md)
agree even through $(77,126)$ and give 234 and 240.
The output includes a conflicting pair for each immediately smaller
window. Minimality concerns these consecutive windows only.

### Depth 162 and a clipped order

The sole candidate vertex 1095 has labels $(162,244)$, where 244
means overflow. [large.py](large.py) checks every incoming unit edge.
The possible parents have exact orders $(p,162)$ with
$p\in\{84,90,108,126,132,135,137,141,145\}$. No parent is reached
by zero. For each, [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
applies through degree $\min(3p,324)$ since $P=\min(3p,324)$.
Hence only $p=108$ produces a tie. Both units from vertex 709 do.

For this parent the same lemma holds through 404. Write its responses
as A and B. Then $A(T)=B-bA^2$ for appended digit b, and
$B(T)=A^3$ through 404. Computing $A(T)$ through 242 uses A
through 134 and B through 242. The cube needs only A through 134.
[large.cpp](large.cpp) requests precisely these degrees in the
[backward traversal](../depth/README.md#why-the-search-covers-all-lengths).
Its parameter changes preserve first terms of H, which suffices
here. The [943 records](large.txt) cover 190 live vertices.
The columns omit the fixed parent vertex. A silent test would
print 729 with coefficient zero. All tests resolved.

## Replay

From the root with Python 3.9+, C++17, GMP and assertions enabled,
run `bash research/chapter18/paths/run.sh`. [verify.py](verify.py)
also takes each of the 33 example rows and checks both endings
using raw integer ghosts through $1296D+J$. It removes initial zeros only at depth 162
to try shorter examples and recomputes the final orders and signed
first terms directly. These 66 checks require no invariance under
deleting zeros. They check attainment separately from coverage.
