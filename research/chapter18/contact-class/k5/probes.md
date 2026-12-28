# K5 · Optimal simultaneous probes for the sparse ratio

[Forecast](prediction.md) · [K4 conventions](../k4/README.md) ·
[Replay](probes.py) · [Distances and certificates](probes.txt)

A probe appends one fixed suffix of unit pairs to the original
input and reads only the terminal width-m negative outcome.
Each probe starts afresh. Choose all suffixes before receiving
any answers. Include the empty suffix among the available choices.
The observation reports nontie, clear through slots 0 to m−1,
or the first surviving slot there, optionally with its C trit.

**Theorem.** For every $m\ge1$, the minimum number of probes
identifying the entire future equivalence class is

| Observations | Minimum |
|---|---:|
| Unsigned | $3^m$ |
| Signed, first sign given | $\lceil3^m/2\rceil$ |
| Signed, first sign unknown, $m\ge3$ | $\lceil3^m/2\rceil$ |
| Signed, first sign unknown, $m=2$ | 9 |
| Signed, first sign unknown, $m=1$ | 2 |

The target at width one omits x even in the signed setting since
no output sees it. These counts use the K4 state spaces across
all histories. They also hold for all sufficiently large common
starting levels by [realization](../../cost33/realization.md).

## Two centers per suffix

Write r for the ratio modulo $v^{m+1}$. The pair p,q acts by
$$
 r\longmapsto (r+p)/(1+v(p+qz(r+p))),\qquad z=-r_0-p.
$$
On each constant fiber it preserves the first degree and the
coefficient of a difference, since the determinant and the two
denominators have constant one. The new constant is $r_0+p$.
At a terminal tie of sign s the clear ratio is
$T_s=(v-s)/(1+sv)$. Pull both clear ratios back through a
suffix. Its two **centers** have different constants. The third
constant gives nontie. On a matching constant the answer is clear
at the center. For first difference in degree d from the center,
the answer is slot $d-1$ and the signed trit is
$x^{d-1}$ times the input difference coefficient. This follows
from K4's output identity and the preserved coefficient.

### Every pair of centers is attainable

We give a constructive argument in the finite permutation group.
Inverses are genuine positive words since the letters permute
the finite state space. Use the two factors
$$
 P_p:r\mapsto(r+p)/(1+pv),\quad
 Q_q:r\mapsto r/(1+qzvr),\quad z=-r_0
$$
with z taken at the input of Q. The letter is $Q_qP_p$.
The product $(Q_{-1}P_p)(Q_1P_p)^{-1}$ gives $Q_1$ and then
both P maps are available. P translates the constant.

On the fiber of constant zero Q is the identity. Fix another
constant b nonzero. We can steer that fiber arbitrarily while
fixing the zero fiber pointwise. Use column coordinates $(1,r)$,
with the ratio taken as second over first. Let E and F be the upper
and lower off-diagonal matrix units and $H=[E,F]$. On b, Q
has matrix $I-bvE$. The constant-preserving word $K=P_{-1}P_1$
has matrix
$$
 \begin{pmatrix}1-v^2&0\\-v&1\end{pmatrix}.
$$
Start with Q at order one. Given a word fixing the zero fiber
and leading on b by a nonzero E multiple at odd order d, take
its commutator with K. This fixes zero pointwise and leads by
a nonzero H multiple at order d+1. From an H term take the
commutator with Q to get E at the next order. Indeed the first
matrix term in a commutator is the bracket of the two leading
terms at the sum of their orders, and $[H,E]=2E$.
On b the induced ratio changes at that order by a nonzero
multiple of $-b^2$ or $-2b$, respectively. Use powers 0,1,2
in increasing order to prescribe all m coefficients.

Translate either constant to zero and conjugate back. Thus
either of two distinct fibers can be adjusted while fixing the
other. A common translation sends any two distinct constants
to the unordered pair $\{1,2\}$. Adjust both images to the
matching clear targets. This proves attainability. The nested
commutator proof makes no short-length claim.

## Counting and constructing probes

Call a ratio modulo $v^m$ a parent. Its three extensions differ
only in degree m. A probe with no center over this parent cannot
distinguish any of the three. Unsigned identification needs two
different centers above every parent, since one leaves two
extensions tied. Signed identification needs at least one.
At width two with x unknown, one center leaves its own extension
with no reading of slot 1, so the two signs there are indistinguishable.
This proves the lower bounds by counting the $3^m$ parents.

Choose two extensions per parent for unsigned identification,
or one where signed suffices. In the width-two unknown-sign case
choose two. Pair the chosen centers with different constants.
Explicitly, order parents by their positive coefficients, cycling
the constant 0,1,2 for each tail. Use one pass with final digit
zero, then a pass with digit one if two extensions are required.
If the resulting list is odd append the first parent with final
digit one. Pair consecutive entries. Each pair is attainable.

For clarity, two distinct constants are separated by a probe
omitting exactly one of them. All three omitted constants occur
when each fiber occurs equally often. With an odd list, at width
one there are two different omissions, still giving three distinct
membership patterns. At larger widths all three occur. Within one
constant, different parents separate using a center over one of
them. For $m\ge3$ one also reads x by choosing a center agreeing
through degree one but differing at degree two. The parent is
already determined, hence that difference is known. At width two
the two centers per parent resolve the extension unsigned, and
at least one then reveals x. At width one the signed last trit
is independent of x. These facts prove all upper bounds.

## Shortest realizations

Reverse breadth-first search from the clear pair gives a shortest
word for each unordered pair of centers. The [replay](probes.py)
checks all $3\cdot9^m$ pairs and independently runs the constructed
families forward on every input with both signs.

| m | Farthest pair distance | Unsigned probes | Signed probes, unknown x | Longest word used, unsigned / signed |
|---:|---:|---:|---:|---:|
| 1 | 4 | 3 | 2 | 3 / 3 |
| 2 | 6 | 9 | 9 | 5 / 5 |
| 3 | 7 | 27 | 14 | 7 / 6 |
| 4 | 9 | 81 | 41 | 9 / 9 |

Distances count appended pairs. The family minimizes probe count.
No simultaneous optimum for maximum word length is asserted.
K4's single distinguishing suffix for two known inputs is a
different task from prescribing two exact centers.
