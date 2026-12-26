# 16.70 · A derivative test and the dimension it allows

Use binary inputs of length m and an output at site s, with
$1\le s<m$. Write the word as $(u,v,b)$ with first s digits u and
last digit b. All ranks below are over the binary field. Use a leading
constant and retain the canonical readings.

## A simultaneous test

Assume the pivot ranks before site s are the full prefix counts.
Assume that at and after s, for $s\le j<m$, they are
$r_j=2^{m-1-j}+1$. The triangular pivot law makes every suffix row
a function of the remaining digits excluding b, plus a constant
multiple of b. This space has dimension exactly $r_j$, so the pivot
rows span it. Consequently a new output h fits at no extra cost iff
$$
 h(u,v,1)+h(u,v,0) = g(u).
$$
Necessity follows at cut s. Sufficiency follows at every later cut by
fixing additional prefix digits. Earlier cuts cannot grow. Adding
any number of qualifying readings together preserves those spaces.
A failing reading increases the rank at s by at least one.

The [replay](check.py) verifies these hypotheses and unique optimality
of $s=\lceil m/2\rceil$ for m from four to ten. Because projecting
to the original outputs never increases rank, moving to another site
cannot save a failing reading. This proves maximality without searching
subsets. For the first jump at any site up to s, cut s still grows,
so the product is at least the baseline times $(r_s+1)/r_s$. For
sites beyond s the replay checks the baseline there already costs
at least that much. It exhibits one extra degree meeting this bound
on top of the entire compatible set at s. Its derivative rows modulo
constants span one dimension and become constant at the next cut.

## The Witt connection

Let $X_k$ denote the integral ghost coordinate with the unused digit
at its own level set to zero. Changing the final bit from zero to one
adds one to coordinate m. In coordinate m+1 the direct input change
and the square term give
$$
 \frac{2^m-2^m((X_m+1)^2-X_m^2)}{2^{m+1}}=-X_m.
$$
Thus for degree d, the derivative above is precisely the degree d
reading of the previous level, reduced modulo two. To classify a new
degree ask whether that older reading depends only on the first s
digits. At six bits the flip may vary across the eight three-digit
prefixes. Requiring it to be constant globally would lose 11 readings.

## An all-length span theorem

Consider the qualifying functions whether or not the pivot ranks
saturate. They have the unique form
$$
 a(u,v)+b g(u).
$$
Their dimension is $2^{m-1}+2^s$. **Ordinary qualifying Witt coefficients
together with the constant span this entire space.** This uses the
[high-degree minors](../independence14/README.md) as a research lemma.

1. Take the first $2^{m-1}$ scheduled coefficients of $X_{m+1}$.
   The last scheduled loss in that block is $2^m$, by substituting
   the first m−1 ones into the loss formula. Degrees are at least
   $2^m$, above the degree of $X_m$. Their derivatives vanish and
   independence gives every function a. The first one is constant.
2. Take the first $2^s$ scheduled degrees of $X_m$, **read at those
   same degrees in $X_{m+1}$**. The previous-level functions depend
   only on u. Indeed the last loss is $2^{s+1}+m-s-2$, one before
   the first possible change from digit s+1 by the first-difference
   formula (when s=m−1 there are no remaining digits). The minor
   gives independence on all u. Their derivatives therefore supply
   a basis for g, including the constant flip.

The two blocks are disjoint. This constructs at least
$2^{m-1}+2^s-1$ distinct informative degrees with the triangular
rank upper bounds at site s for every m and s in range. Calling this
a saving relative to the **optimal pivot cost** additionally requires
the placement and rank hypotheses above. The finite tests verify both
the scheduled basis and those hypotheses in the displayed range.
No all-length count of qualifying degrees or minimum distance follows
from the dimension alone.
