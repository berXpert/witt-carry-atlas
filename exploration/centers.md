# How short can the middle run be?

The [original question](../OPEN-QUESTIONS.md#how-short-can-a-center-be-for-a-prescribed-index)
asks for the shortest opposed center of family f and index j. Use the
[transfer recurrence and normalization](opposed-indices.md). These
lengths count center digits only. They are exact finite minima for that
recurrence. They do not minimize the length of an arbitrary Witt word
with the same ratio.

| j | f = 1 | f = 2 |
|---:|---:|---:|
| 1 | 4 | 4 |
| 2 | 8 | 6 |
| 3 | 10 | 10 |
| 4 | 20 | 20 |
| 5 | 24 | 24 |
| 6 | 30 | 14 |
| 7 | 26 | 32 |
| 8 | 32 | 38 |
| 9 | 34 | 28 |
| 10 | 44 | 42 |
| 11 | 48 | 48 |
| 12 | >52 | 48 |

The [witnesses](centers.txt) add seven minima beyond the previous
32-digit enumeration. Every index exists by 05.5. At (12,1) this
search gives only a lower bound. The jump from (5,2) to (6,2) already
rules out monotone growth. Also, each step matrix has degree at most
one. A center of length 2k has k−1 steps, so its index is at most
k−1. In particular the 14-digit witness at (6,2) attains the general
lower bound $2(j+1)$.

## Why matching halves is exact

Normalize the first sign to 1. Let the transfer product be $M=RL$,
where L acts first. A vanishing readout through a given degree means
the first row of M equals $(1,-m_1)$ to that precision. Each factor
has determinant $1-bz$ with constant 1. Hence the two rows to match
at the split are
$$
(1,-m_1)L^{-1},\\qquad (1,0)R.
$$
Start at opposite ends and propagate these rows to a common state
$(b,m)$. For the inverse step first divide the second component by
$1-bz$, then subtract $hmz$ times that quotient from the first,
then add the next sign times the new first to the second. For the
reverse traversal multiply by the original step, recovering the old
residue by adding the current sign. Ignore the redundant h choice
only at old residue zero. Every compatible split is enumerated.

If the rows first differ at degree j by $(u,v)$, multiplication by
$L(0)$ carries this to $(u,v-(m_1-m)u)$. Thus the U component of the
readout is $-(v+mu)$ and the T component is u at that degree.
Compare coefficient keys in order $(v+mu,u)$ at each degree. A first
difference in the first slot gives family 1, in the second family 2.
This is why the code sorts transformed rows before comparing prefixes.

[Search](centers.cpp) groups by split state, then recursively by
common key prefixes. Each split into different next values is tested
for a left row and a right row in different groups. No matching
product is discarded. Degree 12 truncation suffices for all displayed
tests, including the exclusion at (12,1). The [second check](centers_check.py)
runs the original forward recurrence on every witness and compares
all 16 older minima with the original scanner. See the
[replay](../CHECKS.md#cycle-twenty-two). This is a computational
result. The general minimum-length formula remains open.
