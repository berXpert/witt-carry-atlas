# Which relations can survive a change of order?

Use the [suffix coefficient convention](../suffix27/README.md).
At the left central cut $j=\lfloor(n-1)/2\rfloor$ let $A$ send a
formal exponent string $e$ to $U_i(e)$ modulo $V$. We work over
$\mathbf F_3$. The following are research arguments and finite
checks, leaving C16.55 open.

## A test with two orders

Restrict $A$ to a permutation-stable family of $N$ strings such as a
single type. Let $K=\ker A$. If $P$ permutes the suffix positions,
the stacked observations $A$ and $AP$ have common kernel
$K\cap P^{-1}K$. Hence
$$
 2\operatorname{rank} A\ge N-\dim(K\cap P^{-1}K).
$$
In particular a trivial intersection at **one** nonidentity order at
each large length suffices for [the one-half limit](../central/limit.md)
if $N=3^{j-o(n)}$. Both maps use the same numeric reading. The second
reorders the same columns. This inequality does not charge a second
set of probes or assume a symmetry of the Witt map.

For an involution, $K\cap PK$ is the direct sum of its symmetric and
antisymmetric relations. Indeed if $v,Pv$ belong to $K$, then both
$v+Pv$ and $v-Pv$ belong to $K$ and recover $v$ since two is
invertible. With $f$ fixed strings the eigenspace dimensions are
$(N+f)/2$ and $(N-f)/2$. Thus a target space of dimension $d$ forces
at least
$$
 \max(0,(N+f)/2-d)+\max(0,(N-f)/2-d)
$$
common relations. Conversely, even just ruling out symmetric
relations would give rank at least $(N+f)/2$.

## The first dependencies

Use $i=n$ and all strings whose three counts differ by at most one.
The [exact elimination](swaps.py) uses the [saved columns](balanced.txt).
Through length ten the rows come from the earlier GMP tables on all
prefixes. At eleven and twelve the restricted rows already establish
full column rank, subject to the [scan checks](scan.md).

| $n$ | $N$ | $\dim K$ | Nonidentity permutations by common-kernel dimension |
|---:|---:|---:|:--|
| 5 | 6 | 3 | 1 with dimension 1 |
| 6 | 6 | 4 | 5 with dimension 2 |
| 7 | 6 | 0 | 5 with dimension 0 |
| 8 | 36 | 18 | 8 with dimension 0, 8 with 1, 1 with 2, 6 with 3 |
| 9 | 36 | 0 | 23 with dimension 0 |
| 10 | 90 | 20 | 119 with dimension 0 |
| 11 | 90 | 0 | 119 with dimension 0 |
| 12 | 90 | 0 | 719 with dimension 0 |

At length eight each transposition fixes six balanced strings.
Its symmetric subspace has dimension 21 against a target of 18.
Each of the six transpositions gives exactly the three forced
relations. The double transposition reversing all four positions
has no fixed strings but still leaves two relations. Even cycle
type does not determine the result. In zero-based one-line notation
the three-cycles `0231` and `2130` have common dimensions zero and one.

At length ten **every** nonidentity reordering separates the
20-dimensional kernel from itself. In particular no nonzero relation
can be symmetric or antisymmetric under even one transposition.
The twenty dimensions of dependence disappear if the coefficients
are constrained to either eigenspace.

## A criterion using many swaps at once

One can replace ordinary balanced strings by signed combinations
while retaining an equivalent asymptotic test. Pair successive suffix
positions from the left. Use the following nine formal pair vectors,
with $ab$ denoting an exponent pair.
$$
 00,\quad 11,\quad 22,\quad
 01\pm10,\quad 02\pm20,\quad 12\pm21 .
$$
A product of such vectors means tensor product followed by the
linear map $A$. Each unequal pair is symmetric or antisymmetric under
its own swap.

**Criterion.** C16.55 is equivalent to the following condition at
each sufficiently large $n$. There is a reading $i=n-o(n)$, with
ordinary exponents prescribed on $o(n)$ positions consisting of
whole pairs and any leftover singleton. In the remaining pairs,
take every ordering of exactly $m$ copies of each of the nine pair
vectors. These images modulo $V$ have rank $3^{j-o(n)}$.

For necessity, the central criterion and the dimension bound
$\dim V\le n+1$ give a reading with rank $3^{j-o(n)}$ modulo $V$
by subadditivity over the $n$ readings. Its number $q=i-j-1$ of
intervening digits satisfies $j-o(n)\le q\le j+1$. The pair vectors
form a basis since each two-term change has determinant $-2$ up to
sign. Therefore the product basis has the same image rank. Group
by singleton exponent if present and by the nine multiplicities
on $b=\lfloor q/2\rfloor$ pairs. Polynomially many groups suffice.
One group still has rank $3^{j-o(n)}=9^{b-o(n)}$.

If the multiplicities have frequencies $p$, the group contains
at most $9^{bH_9(p)}$ words. Indeed each word under independent
draws with these frequencies has probability $9^{-bH_9(p)}$,
where $H_9(p)=-\sum p_k\log_9 p_k$ and zero terms contribute zero.
Entropy has its unique maximum one at the uniform distribution,
so each multiplicity is $b/9+o(n)$. Mark the excess of each pair
vector over the smallest multiplicity $m$. With $s=b-9m=o(n)$
the choices of marked locations and symbols number at most
$\binom bs 9^s=3^{o(n)}$. Expand their symbols into at most $2^s$
ordinary prescriptions. The original group lies in the sum of the
resulting spaces, so one prescription retains rank $3^{j-o(n)}$.
Sufficiency follows because all these images are linear combinations
of ordinary suffix columns.

This forces $3m$ simultaneous antisymmetric pairs, with the positions
allowed to vary. Each product expands into $2^{6m}$ distinct ordinary
strings, all with exactly $6m$ occurrences of each exponent on the
unmarked positions. Fixing the antisymmetric positions in advance
would cost an exponential factor in this counting argument.

The [finite check](swaps.txt) splits ordinary balanced families by
the number of antisymmetric pairs in the product basis. At length ten
the three groups have gains 33, 42 and 15 separately. Their sum of
90 drops to 70 when combined. At eleven the same groups give a
direct sum. The analogous sizes at twelve are 21, 36, 27 and 6.
The fully equidistributed nine-symbol test requires at least eighteen
free positions, well beyond these data.
