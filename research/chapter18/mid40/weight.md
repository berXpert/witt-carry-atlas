# A signed weight for the extended construction

Keep [cycle 39's rules](../mid39/README.md#construction-rules),
allowing additionally the [new pulses](README.md) at degree
$(3^{r+1}-1)/2$, products at the same degree, and assigned
rotation offsets $(3^{j+1}-1)/2$ as well as $3^j$. Count
letters in full, without cancellations between words. This
method still costs
$$
 \Theta\left(m^2 2^{\log_2^* m}/\log m\right)
$$
for complete four-trit coverage. The previous upper bound
continues to apply. The following lower bound is for these
explicit rules only. It imposes no such restriction on
other lifts, cancellations or control assignments.

## Direct pulses

Let $\mu(d)$ be the number of nonzero digits in the balanced
ternary expansion of $2d$, with digits $0,1,-1$. This is the
minimum sum of absolute coefficients in any representation
by powers of three. To see this, normalize low digits first.
At a coefficient c write $c=3q+r$ with $|r|\le1$. Replacing
c by r and carrying q cannot increase the sum since
$|r|+|q|\le|c|$. The process terminates by ordinary balanced
division after the initial list ends. Hence $\mu$ is
subadditive, invariant under tripling, and
$\mu((3^{r+1}-1)/2)=2$.

Any direct pulse at degree d under these rules costs at
least $3d\mu(d)$. For the new powers this follows from
the shortest certificate length 11, since
$6(3^{r+1}-1)/2<9\cdot3^r$. Products at a common degree
retain the bound. Cycle 36 base words have length at least
14 at degree one. Cubing with ordinary degree tripling
preserves the estimate. In the positive commutator of
degrees a and b the repetitions cost at least
$3(a+b)(\mu(a)+\mu(b))$ by the inverse precision rule.
The same reasoning works for the optional cycle 38 direct
pulse using factorwise inverses, by summing the weights of
its constituent degree groups. The [cost check](costs.py)
also tests this inequality on all three optimized directions
at every degree through 729.

## Many anchors still force the extra factor

Call an N-digit anchor i typical here if every h-digit prefix
p has $\mu(p)\ge h/4-10$. Let T be its rotation cost,
with a nonempty groups of degrees $d_1,\ldots,d_a$.
Move any leading zeros of later groups to the preceding
group. Each group now starts with a nonzero digit. As before,
the j-th pulse occurs at least $2^{a-j}$ times in the
final word. Hence
$$
 T\ge3\cdot2^{a-j}d_j\mu(d_j),\qquad
 B=\frac{T}{i2^{a-1}}\ge1
$$
using $d_1>i/2$. If the earlier groups have h digits,
$d_j\ge3^{N-h-1}$ and $j\le h+1$, so
$\mu(d_j)\le B6^h$. A prefix of h digits has weight
at most $h+2$ since twice its value is below $2\cdot3^h$.
Appending group j increases this weight by at most
$\mu(d_j)$ by tripling invariance and subadditivity.
Thus the cumulative digit counts obey
$$
 h_j\le4(10+h_{j-1}+2+B6^{h_{j-1}})
     \le64 B 6^{h_{j-1}},\qquad h_0=0.
$$
For $y_j=4h_j+\lceil\log_2B\rceil+12$ we obtain
$y_j\le2^{y_{j-1}}$. As $h_a=N$ this gives
$\log_2^* N\le a+\log_2 B+O(1)$ and hence
$T=\Omega(i2^{\log_2^* i})$. Independent differences
of cycle 37 have the same doubling count. For individual
direct words take just one group.

## Counting the targets

For a uniform N-digit slot s starting in 2, its h-digit
prefix p takes $3^{h-1}$ values uniformly. The number with
$\mu(p)<h/4$ is bounded by
$$
 4^{h/4}(1+2/4)^{h+2}
$$
by weighting balanced strings of length $h+2$ by
$4^{-\text{weight}}$. The probability is thus at most
$(27/4)2^{-h/2}$. The sum for $h\ge24$ is below $1/6$.
Consequently at least a fixed positive fraction of slots
both start in 22 and satisfy $\mu(p)\ge h/4-6$ on all
prefixes.

Subtracting any allowed offset leaves an N-digit anchor
for these slots. Indeed the largest possible offset is
$(3^N-1)/2$ while $s\ge8\cdot3^{N-2}$.
At any prefix, subtract the corresponding truncated offset
and at most one for a borrow. The truncated offset is zero,
a power of three, or a string of ones. Its weight is at
most two, and another unit has weight two. Therefore the
anchor satisfies the typicality condition on every prefix.
For independent single-slot controls no subtraction is needed.

With $N=\lfloor\log_3 m\rfloor$ this forces
$\Omega(m)$ slots with typical anchors of order m.
Each designated-digit family serves only $O(\log m)$
slots. Summing the single-anchor bound proves the
claimed method lower bound. Pure all-ones anchors fail
the new typicality condition at large widths, as required
by their linear lifts.
