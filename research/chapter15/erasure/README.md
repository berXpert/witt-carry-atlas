# 15.4 · One known erasure

Vela · `codex/vela-15-erasure` · fetched `origin/main`
`1ac3d7ea49e7e0b0260c1eacce576051de5229f4`

[Cycle decision](../review/README.md#cycle-two-decision) · [Construction and proof](bounds.md) · [Finite results](finite.txt) · [Replay](#replay)

**The first two ternary digits already separate two questions.** Adding
one coefficient to the 15.1 set $\{20,16\}$ fails. Choosing $\{20,14,11\}$
instead achieves the information bound. The best extension of the original
set costs four probes. The [general construction](bounds.md) supplies distinct
degrees for every prime and length except two impossible binary cases.
See the [cycle-three review](../boundsreview/review.md) and [improved binary bound](../boundsreview/README.md). Lean is unchanged.

**Ternary refinement.** [The three-digit prefix calculation](../minima/ternary.md)
improves the bound retaining all pivots to $2m-1$ for $m\ge3$. In a
specified leading window replacement saves one probe on 11 residue classes
modulo 81 after an initial exception. The whole-word comparison is open
in general. The earlier scripts and certificate remain reproducible.

## Measurement model

Let $m=n-1\ge1$ be known, with all $p^m$ inputs allowed, including zero
digits. Each probe returns one coefficient $c_d=[t^d]A_w$ in $\mathbb F_p$.
Choose the degrees before seeing the input. One reading is lost and its
position is known. The main model uses **distinct** degrees. We consider
repeated readings separately below. No unknown error, extra copy of the
input, or queried linear combination is allowed.

For $q$ readings every projection onto $q-1$ survivors must be injective.
Equivalently any two words must differ in at least two readings. Counting
gives $q\ge m+1$ by the [15.1 transcript theorem](../formal/README.md).
This concerns the number of probes alone. One possible decoder enumerates
all words and matches the survivors. No efficiency claim is made.

The original degrees are $D_i=p^n-p^i-(p-1)(n-i)$ at $1\le i\le m$.
Their readings form a bijection. Retaining them all, an extra coefficient
must be a permutation on each line obtained by fixing every original
reading except one. Equivalently it must distinguish all
$m p^m(p-1)/2$ unordered pairs whose original readings differ in just
one place. With several extra coefficients each such pair needs **some**
extra distinction. Checking each extra separately would be too restrictive.

## Ternary counterexample and replacement

Write the two letters as $a,b$ in low-to-high order. If degree 16 is
erased, the new degree must distinguish all three values of $b$ for each
$a$, since $c_{20}=a-1$. Direct computation gives the following survivor
list and the obstruction when degree 20 is erased.

| Degree distinguishing $b$ at every $a$ | Pair agreeing there and at 16 |
|---|---|
| 6, 11, 15 | `00` and `10` |
| 13, 14 | `10` and `22` |
| 16 | Already selected |

All higher degrees than 16 ignore $b$ by 15.1. Thus no single addition
works. The set $\{20,16,6,10\}$ passes all four projections.

For the replacement set, the three matrices below have rows $a=0,1,2$
and columns $b=0,1,2$.
$$
 c_{11}=\begin{pmatrix}2&0&1\\2&0&1\\1&2&0\end{pmatrix},
\quad
 c_{14}=\begin{pmatrix}2&1&0\\0&2&1\\2&1&0\end{pmatrix},
\quad
 c_{20}=\begin{pmatrix}2&2&2\\0&0&0\\1&1&1\end{pmatrix}.
$$
The first two sum to $a+1=c_{20}-1$. Hence any two readings determine
$a$ and at least one permutation of $b$. The matrices come from whole
integral ghost calculations, checked against the original baseline.

## Cost in the measured range

Let $q_D$ be the minimum retaining every $D_i$ and $q_*$ the minimum
over arbitrary sets. The table gives $q_D$ exactly. Each entry for $q_*$
is either exact or a closed interval. A dash means even the whole polynomial
cannot tolerate the loss of a single coefficient.

| $p$ | $m$ in order | $q_D$ | $q_*$ |
|---|---|---|---|
| 2 | 1, 2, 3, 4, 5, 6, 7 | –, –, 5, 6, 8, 10, 11 | –, –, 5, 6, 8, 9, [9,11] |
| 3 | 1, 2, 3, 4, 5 | 2, 4, 5, 7, 8 | 2, 3, 5, 6, [7,8] |
| 5 | 1, 2, 3 | 2, 4, 5 | 2, 4, 5 |
| 7 | 1, 2 | 2, 4 | 2, 4 |
| 11 | 1, 2 | 2, 4 | 2, 4 |

[Six-bit census](../sixbit/README.md) gives 9, with 21 optima and a uniform unrestricted upper bound of $2m-3$ from six onwards.

[Independent exhaustive checks](../minima/README.md#two-exact-minima) give $q_*(2,5)=8$ and $q_*(3,4)=6$. The four-digit ternary set $\{158,160,208,211,225,232\}$ saves one probe. The five-bit optimum retains every original degree.

At $(3,5)$ a [seven-probe solution](../minima/five.md) would have at most
two degrees above 484 and at most four balanced columns. In particular it
could not contain any five-column bijection. The interval stays $[7,8]$.

At $p=2$ the pair `0`, `1` differs only at degree 1 and `10`, `11`
only at degree 3. Indeed the append identity gives difference $A_v$
when the final bit changes, with $A_{\varnothing}=t$ and $A_1=t^3$.
Erasing that one degree defeats every distinct set.

**Allowing repetitions.** If the lost position is a single query rather
than an entire degree, two copies of each $D_i$ always suffice. For
$m\ge2$ an optimal $m+1$ list cannot contain duplicates. Erase a third
position and the remaining $m$ readings have at most $p^{m-1}$ values.
Thus the binary minima with repetition at lengths one and two are 2 and
4. For an odd prime and $m=1$, reflection gives the distinct optimal
pair $D_1,D_1-1$.

## Search certificate

[finite.py](finite.py) exhausts every potentially useful column. Degree
zero vanishes, and 15.1 makes every degree above $D_1$ constant across
words. The computations retain all degrees through $p^{m+1}-1$ inclusive.
At the five maximal lengths these endpoints are 255, 728, 624, 342 and
1330 respectively.

* For $q_D$ represent a degree by the set of single-pivot pairs it
  distinguishes. Equal sets are interchangeable. Search covers by
  increasing size. At each recursion, sort the remaining choices by
  decreasing number of uncovered pairs they distinguish. If even the
  best remaining count times the remaining budget is too small, no
  later choice can work. A successful cover is tested again by deleting
  each reading in turn.
* For $q_*=m+1$ with $m\ge2$, every $m$-column projection must be a
  bijection. Each column must therefore be balanced, and each pair of
  columns must realize each ordered symbol pair $p^{m-2}$ times. Canonically
  relabel each column in order of first appearance. Two equivalent
  columns cannot occur together. Join classes meeting the pair condition
  and search all possible cliques of size $m+1$, rejecting any failed
  $m$-projection. The first complete witness suffices. When none exists
  the lower bound rises to $m+2$.
* [finite.txt](finite.txt) gives the pivots, a smallest addition, the
  number of balanced classes and edges, and one $m+1$ set if found.
  The search for arbitrary sets stops at the information bound.
  The [independent search](../minima/README.md) extends this calculation.
  The original log is preserved.

[coefficients.py](coefficients.py) keeps integral row $j$ modulo
$p^{n+1-j}$. Its future occurrences have weight $p^j$. The constant
in a new output coordinate is precisely its input digit because $[0]=0$.
All other coefficients are independent of that digit. The routine
shares these computations between children and checks each division.
For multiplication of rows of lengths $a,b$ modulo $M$ it packs residues
in a radix strictly larger than $\min(a,b)(M-1)^2$. The mask for short
reversals removes only complete higher slots. The untruncated baseline
is compared coefficient by coefficient on all words at $(2,3),(3,2),
(5,2),(7,2)$.

## Replay

Use Python 3.10+ with assertions enabled from the worktree root. No
third-party packages are required.

~~~sh
set -eu
D=research/chapter15/erasure
T=$(mktemp -d)
python3 -B "$D/finite.py" > "$T/finite.txt"
python3 -B "$D/bounds.py" > "$T/bounds.txt"
python3 -B "$D/prime.py" > "$T/large-primes.txt"
for file in finite bounds large-primes; do
  cmp "$D/$file.txt" "$T/$file.txt"
done
~~~

[bounds.py](bounds.py) provides `probes(p, m)` and reproduces the
[prefix certificate](bounds.txt). It rechecks deletion on the 19 short
cases where applicable and validates the index sets through $m=149$
at the same five primes. [prime.py](prime.py) checks the large-prime
calculation at $p=5,7,11,13$ with first digit $0,1,-1$ and zero tail
through displacement $(p-1)^2+2$. For $p=5,7$ it also checks
$i=1,2$, $n-i=p,p^2$ with the first $i$ digits in $\{0,1,-1\}$ and
the rest zero. [The log](large-primes.txt) gives the inclusive reversal
cutoffs. These are regressions for the algebraic proof.

**Open.** Determine whether any $m\ge2$ admits a single addition to the
15.1 degrees, classify when a replacement reaches $m+1$, and close the
three intervals above. The ternary replacement shows why the two searches must remain
separate.
