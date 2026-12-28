# Rotation length and the cost of a dense anchor

Cycle 39 · base `b07326cf07698c62ecdac07ba757fba690ab5d31` ·
[forecast](prediction.md) · [lengths](costs.txt) ·
[controls](checks.txt) · [comparison](comparison.txt)

**Research result.** Write $L(n)=\log_2^* n$ for the number
of binary logarithms needed to reach at most one. The four-trit
coverage length of [cycle 37](../mid37/README.md) satisfies
$$
 5m+5<N_m(\ell)
    =O\left(\frac{m^2\,2^{L(m)}}{\log m}\right).
$$
The first inequality is inherited. The upper bound replaces
the log log factor in [cycle 38](../mid38/README.md) by a
slower, still unbounded factor. The rotation construction
specified below has a matching method lower bound. One
rotation at anchor i costs $O(i\,2^{L(i)})$ for offsets
at most i and needs $\Omega(i\,2^{L(i)})$ on dense anchors.
Linear cost there requires leaving at least one of the
specified construction rules. Linear cost for unrestricted
positive words remains open.

As before, the word has first unit $-\ell$ and n subsequent
pairs, with any number of initial zeros. At $M=3^n$ prescribe
the [sparse lists](../support/README.md) through m and both
midpoints $A[3M],B[5M]$, together with both readings of
$A[3M+1]$, one for no initial zeros and one common to all
positive counts. A single unit string realizes them
simultaneously in the original parameter. Pair counts are
exact. Longer lengths use the invertible padding in the
[41-pair allowance](../mid36/README.md#assembling-a-word-of-any-sufficient-length).

## Construction rules

Use x for slot number and write $O(t)$ for matrices divisible
by $x^t$. The [cycle 36 loops](../mid36/README.md#loops-preserving-the-arithmetic-trits)
return to second constant zero and fix both offset readings
and the chosen midpoint, zero or $(1,0)^t$. Their degree-one
directions are
$$
 H=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 K=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 S=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
A direct pulse of degree d and direction D has matrix
$I+x^d D+O(d+1)$. Length counts all letters, with repetitions.
Here are the rules for the method bounds.

1. Use the cycle 36 base words, positive cubes, and positive
   commutators. For a split $d=a+b$ use lifts U,V at a,b.
   In the matrix product $UVU^{-1}V^{-1}$ implement the
   inverses by $J_a-1,J_b-1$ forward copies respectively,
   where $J_t$ is the least power of three strictly above
   $d/t$. Exchange U and V for the opposite bracket.
   The [cycle 38 direct pulse](../mid38/README.md#positive-words-for-individual-matrices)
   with factorwise positive inverses is also allowed.
2. Use the [cycle 38 rotations](../mid38/README.md#moving-several-digits-together)
   with contiguous groups in the ternary expansion of the
   anchor i. Drop zero groups. Their degrees $d_1,\ldots,d_a$
   sum to i and each outweighs all the subsequent ones.
   Start with the pair of complementary rotations, and for
   each subsequent degree t replace $A,B$ by $AWB,AW^2B$
   with the direct S pulse W of degree t. Use the final A.
3. Concatenate such words to cover designated slots $i+3^j$
   by distinct digits of their rotation parameters.
   Independent single-slot controls from cycles 36–37
   may also be used. The method lower bound counts these
   concatenated words without sharing letters across them.

These rules count a particular positive implementation.
An identity that shortens an inverse, new primitive words,
or a way to use undesignated higher coefficients can fall
outside it.

## Faster direct pulses

For any degree t with b ternary digits the direct pulse costs
at most
$$
 63t\,6^{\lceil\log_2 b\rceil}\le378t b^3             \tag{1}
$$

A factor $3^j$ may be removed before counting digits and
restored by cubing, since H and S cube to themselves and
K cubes to its negative with either sign available. The
one-digit costs are at most 21 for degree one and 126
for degree two, by using one bracket.

Split the digits into two halves, keeping place values.
If the lower half vanishes, remove its powers of three.
Otherwise let the degrees be a and c. Use a bracket in the
desired direction from $[K,S]=H$, $[H,S]=K$, $[H,K]=S$.
The positive replacement is exact through degree t since
$(I+Z)^{J_a}=I+Z^{J_a}$ and $aJ_a>t$, and likewise for c.
The commutator differs from I first through the bracket at
$t=a+c$, by subtracting VU from UV. As $aJ_a,cJ_c\le3t$,
the cost divided by t is at most six times the greater
normalized child cost. Both child digit counts after stripping
place values are at most $\lceil b/2\rceil$. This proves (1).

## Faster rotation

After h digits of i take $2^{\lfloor h/2\rfloor}$ more,
clipped to the remaining length. If i has N digits, a group
degree t is below $3^{N-h}$ and has at most
$2^{\lfloor h/2\rfloor}$ digits after removing its place value.
Each direct pulse therefore costs $O(i)$ by (1), since
$2^{3/2}<3$. The initial rotation using a degree-one S word
V has the form
$$
 V^p U V^{J-p},\quad V^p U^2 V^{J-p},
$$
where U is a pulse at $d_1$, and J is the least power of
three at least $3\max(d_1,3^{j_{\max}})$ for the assigned
digits. Thus J is $O(i)$ when the assigned offsets are at
most i. Each later step at most doubles the longer word
and adds $O(i)$.

There are at most $L(N)+O(1)$ groups. Indeed once $h\ge6$
put $y=h/2-2$. On each full step the next value is at least
$2^y$. Starting from at least one this reaches N within
$L(N)$ further steps. Clipping and dropping zero groups do
not increase the bound. This proves the upper bound per
rotation. The [residue cover](../mid38/README.md#adjacent-slots-and-length)
uses $O(m/\log m)$ anchors in the upper dyadic interval and
offsets at most the anchor. The [first-change proof](../mid38/README.md#moving-several-digits-together)
is unchanged because it uses only the prescribed leading
directions. Summing over successive intervals gives the
claimed upper bound.

## Why this implementation cannot be linear on all anchors

Let $s(t)$ be the sum of ternary digits. Every direct pulse
under rule 1 costs at least $14t s(t)$. The base words have
length at least 14. Cubing preserves the digit sum and triples
the cost. At a bracket the cost is at least
$14t(s(a)+s(c))\ge14t s(t)$ by the repetition counts and
digit-sum subadditivity. This also covers the balanced
cycle 36 bracket, where three copies of each factor suffice.
For the optional cycle 38 construction at least one factor
appears for every group degree d and its repetitions across
the two alternatives cost at least $14t s(d)$. The group
digit sums add to $s(t)$.

Call an N-digit anchor dense here if every prefix of h digits
has at least $h/4-5$ nonzero digits. For example, all ones
qualifies. Write T for the cost of one rotation, and a for
the number of nonempty groups. Each pulse at group j occurs
at least $2^{a-j}$ times in the final word, since both
branches use it and each later insertion uses both branches.
Thus
$$
 T\ge 14\cdot2^{a-j} d_j s(d_j)
 \quad(1\le j\le a),\qquad B=\frac{T}{3i2^a}\ge1,
$$
using $d_1>i/2$. Absorb all-zero groups into the preceding
nonempty group. Assign any initial zero digits of the next
group there too, so each group begins with a nonzero digit.
Let $h_j$ be the cumulative digit counts with $h_0=0$.
For $h=h_{j-1}$ we have $d_j\ge3^{N-h-1}$ and $j\le h+1$.
Consequently
$$
 s(d_j)\le (3/14)B2^j 3^{h+1}\le 2B6^h,\qquad
 h_j\le4(5+h+s(d_j))\le32B6^h .
$$
The second inequality uses density only on the whole prefix.
Putting $y_j=4h_j+\lceil\log_2 B\rceil+10$ gives
$y_j\le 2^{y_{j-1}}$. Hence
$$
 L(N)\le a+L(y_0)\le a+\log_2 B+O(1).
$$
Since $L(i)=L(N)+O(1)$, this forces
$T=\Omega(i2^{L(i)})$. The same argument covers the
independent descending differences of cycle 37 if used for
a single slot, since each noninitial insertion also doubles
the earlier copies. For a direct one-slot word use a single
group.

**Many targets force dense anchors.** Consider all N-digit
slots beginning with 2. At least half have every h-digit
prefix containing $h/4-4$ or more nonzero digits. For a
uniform slot in this interval, if C counts nonzero digits
of a prefix then $\mathbb E 2^{-C}=(2/3)^{h-1}/2$.
For $h\ge16$ the probability of $C<h/4$ is at most
$(3/4)(4/5)^h$ by Markov's inequality. Summing gives
less than one half and shorter prefixes need no test.
Subtracting any admissible $3^j$ removes at most one
nonzero digit in each prefix, since a borrow replaces
zeros by twos. The leading digit stays nonzero. Thus
every possible anchor for such a slot is dense and at
least $3^{N-1}$.

Take $N=\lfloor\log_3 m\rfloor$ so these slots are at
most m and there are $\Omega(m)$ of them. Each rotation
can cover only $O(\log m)$ designated slots. Together with
the dense-anchor bound this forces
$\Omega(m^2 2^{L(m)}/\log m)$ pairs for this implementation.
The conclusion does not apply to arbitrary unit strings.

## More than logarithmically many digits in one word

Here is a different allocation of the rotations. For
$j=1,\ldots,r$ use one family in each direction at
anchor $3^j$, assigning $3^j+3^h$ for $0\le h<j$.
All those positions are distinct. The two words at level
j cost $2(14\cdot3+21)3^j$ pairs, using pure cubes and
the rotation with no insertions. Their concatenation
therefore controls $r(r+1)$ trits in
$63(3^{r+1}-3)$ central pairs through $m=4\cdot3^{r-1}$.
The two directions vary the two sparse coefficients there
independently by the same first-change calculation. A fixed
suffix acts by an invertible constant matrix at the first
difference, so both coordinates can still be solved.

This gives $\Theta((\log m)^2)$ free trits with linear
length while retaining all four arithmetic readings.
Only $O(\log m)$ of these trits occur in the upper half.
The positions are sparse and this comparison does not
give linear cost for a full interval.

## Replay and scope

[recursive.py](recursive.py) compares the previous direct
implementation with cubes and all two-child splits using
the positive inverse rule. It keeps the preceding finite
greedy allocation and optimizes the groups as in cycle 38.
[Pair counts](costs.txt) list width, earlier and new lengths,
and number of shared groups. At width 42 the count falls
from 104999 to 94079, and at width 729 from 38146653 to
31879959. Width twelve stays at 5249. These lengths are
sufficient and are not claimed minimal.

[verify.py](verify.py) reruns the [matrix and word controls](checks.txt),
including 126 direct slopes and 164 first changes through
width 42, the four previous low holes at exact and padded
lengths and six full width-twelve targets. [compare.py](compare.py)
checks two geometric allocations at width 36 with 12 free
sparse trits and 4955 pairs including the prefix and suffix,
for zero and nonzero midpoints. Its [large-anchor output](comparison.txt)
uses only the balanced cost recurrence on all-ones ternary
inputs up to 8192 digits. The reported ratios are floors.
No new long ghost reconstruction or derivative claim is made.

~~~sh
set -eo pipefail
python3 -B recursive.py | diff -u costs.txt -
python3 -B verify.py | diff -u checks.txt -
python3 -B compare.py | diff -u comparison.txt -
~~~
