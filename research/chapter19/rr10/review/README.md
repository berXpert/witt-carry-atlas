# RR10 independent review · Testing the 415 rows

Base `bcc2a0f4511c98621c4102c06802307d76927ce8` ·
[Forecast](../forecast.md) `f1bd212f` · [Replay](check.py) · [Counts](expected.txt)

The [415 weights](../rows.txt) are independent modulo the span of
contained plane sums on the [RR8 point image](../../rr8/image/README.md).
Together they fill the cubic annihilator. This is a calculation on
distinct observations over $\mathbf F_3$. The word enumeration and
substitution analysis are inputs to this review.

## A support bound independent of the census

**Any nonzero weight annihilating all cubics on a finite ternary
point set is either constant on an affine plane and zero elsewhere,
or has support at least twelve.** In particular every support-12
row in this independent family has minimum possible support outside
the span of plane sums. This does not give an optimal basis or assert
minimality of any longer row.

Let S be the support, r its affine dimension and $H_i$ the dimension
of degree-at-most-i polynomial evaluations on S. Work in affine
coordinates on its hull, which extend to affine forms on the ambient
space. The pairing weighted by the nonzero entries on S is nondegenerate.
Since products of linear and quadratic readings have degree at most
three, the two spaces are orthogonal. Thus
$$
|S|\ge H_1+H_2,\qquad H_1=r+1.
$$

Retain successive independent monomials in graded lexicographic order.
These form a basis of functions on S by polynomial interpolation.
They are closed under divisors because a dependence on earlier monomials
remains one after multiplication. No exponent exceeds two, by $z^3=z$.
Since $H_3<|S|$, a monomial of degree four is retained, possibly as
a divisor of a higher one. Its exponent pattern is $(2,2)$, $(2,1,1)$
or $(1,1,1,1)$. The respective numbers of quadratic divisors are
three, four or six.

In particular $r\ge2$ and $H_2\ge r+4$. For $r\ge4$ this already
forces $|S|\ge13$. If $r=3$ and $|S|\le11$, equality forces exactly
three retained quadratic monomials $a^2,ab,b^2$ for two variables a,b.
All retained monomials of degree at least two therefore use only a,b.
There are at most nine reduced monomials in these two variables,
plus the third variable, giving $|S|\le10$ in contradiction to
$H_1+H_2=11$. If $r=2$ the nine divisors of $a^2b^2$ force the
whole plane. Its cubic rank is eight, so its only annihilators are
the constant weights.

## What equality at twelve forces

**Every support-12 cubic annihilator is the difference of two plane
indicators with a common line, up to a nonzero scalar.** The planes
lie in the ambient space. Only their symmetric difference has to
belong to the observation set.

By the bound above the affine hull of S has dimension three. Extend
the weight by zero on this hull. It is a polynomial of degree at most
two, since the full ternary three-space has complementary ranks
10 and 17 through degrees two and three. Indeed every product of
these degrees sums to zero, as total degree five cannot give exponent
two in each variable. Counting reduced monomials then gives equality
with the cubic annihilator.

The quadratic vanishes at exactly $27-12=15$ points. Diagonalize
its quadratic part over the field of odd characteristic and complete
the squares. A nonzero linear term in a remaining variable would give
exactly nine zeros by solving in that variable. In the absence of
such a term the following counts suffice.

* Rank zero or one gives a multiple of nine zeros.
* With two squares, $u^2+v^2$ takes the three values $0,1,2$ with
  counts $1,4,4$. The difference $u^2-v^2$ gives $5,2,2$. Overall
  scaling and a constant permute the values. The unused third variable
  multiplies every count by three. Fifteen zeros therefore require
  opposite signs and zero constant after completing squares.
* For rank three a third square adds a count from one of these lists
  to twice a count from a **different** position of that same list.
  This is at most 12.

Thus the weight equals $\lambda ab$ for independent affine coordinates
$a=u-v$ and $b=u+v$. In the ternary field
$$
1_{a=b}-1_{a=-b}=(a+b)^2-(a-b)^2=ab.
$$
The shared line $a=b=0$ cancels. If both planes were contained in
the image the row would already be in the plane span. The replay
reconstructs the two planes from the affine hulls of the positive
and negative supports. It verifies that their symmetric difference
is the support and at least one point on the common line is absent.

## Verification without choosing the construction's coordinates

Use the [RR9 block decomposition](../../rr9/planes.md). In each of
the four large blocks check directly that the last eight coordinates
give an affine parametrization of the full ternary eight-space. Select
the 157 points whose last eight trits sum to at least 13 as integers.
These are the degree-three [Newton nodes](../../rr9/review/README.md)
in reverse order $2,1,0$, since $\sum_i(2-v_i)\le3$. Adjoin all
132 residual points. A cubic vanishing on those 760 nodes vanishes
on the whole image.

Reduce all ambient monomials through degree three on the nodes.
The 327 retained monomials span all cubic readings. Evaluate them
at each actual support point, even outside the sample. Their weighted
sums must vanish for every row. For a large block the same moments
restricted to the block determine the weight modulo its plane sums,
by the RR9 full-space theorem. For a small block retain point weights
and enumerate planes by pairs of complete lines through their least
point. This gives a residual plane rank of 18. After reducing against
those rows, all 415 projected weights add new pivots.

## Nested comparisons

The same 327 monomials span cubic evaluations on every subset. We
compute restricted moments independently on each block, then on each
sign sector. At each prefix the ranks below measure the action of
the given tests on those piecewise cubic function spaces. The first
column after the prefix measures independence modulo planes.

| Through row | Modulo planes | One cubic per block | One per sector | RR8 targets |
|---|---:|---:|---:|---:|
| 10 | 10 | 0 | 0 | 0 |
| 234 | 234 | 224 | 0 | 0 |
| 382 | 382 | 372 | 148 | 0 |
| 407 | 407 | 397 | 173 | 2 |
| 415 | 415 | 405 | 181 | 2 |

The dimensions left by plane tests, separate block cubics, sector
cubics and pooled cubics are $742,732,508,327$. Hence the successive
losses of 10, 224 and 181 are attained. On the five depth indicators
in increasing depth order and the observed trit, rows 383 and 384
pair as $(0,0,0,1,2,0)$ and $(0,0,0,0,0,2)$. These span the
[RR8 target obstruction](../../rr8/planes.md). The output includes
support histograms by family.

Run from this directory with Python 3 and assertions enabled.

~~~sh
python3 -B check.py ../rows.txt | diff -u expected.txt -
~~~
