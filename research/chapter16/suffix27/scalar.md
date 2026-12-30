# A full prefix rank from one late reading

Written argument for the [actual ternary numeric probes](../../chapter15/README.md).
See [Cycle 27](README.md) for the base, central tests and scope. Every
rank here is over the ternary field. Write $j$ for the prefix length,
$m=n+1$ for the Witt index and $t=m-i$ for the distance of probe $f_i$.

## Main statement

Put $K=3^j$, $j\ge1$, and set

$$
 d=j+\tfrac12\left(\tfrac32 K(K-1)-jK\right)-2,\qquad
 D=5+3^{d+1}-2\cdot 3^{j+1}.
$$

For every $n\ge d+2D-1$ **one** probe $f_i$ with
$D/2-1\le t\le 3D/2-1$ has rank $K$ at cut $j$. Its position can
depend on $n$. For example the construction gives $n\ge29$ at
$j=1$. Already at $j=2$ the sufficient length is above $10^{22}$.

Consequently, for $j=\lfloor\tfrac12\log_3\log_3 n\rfloor$
and all sufficiently large $n$, one probe of index $n-o(n)$ attains
the full row rank $3^j$. Indeed $d\sim 3K^2/4$ and
$K^2\le\log_3 n$, so $D\le n^{3/4+o(1)}$.
This concerns growing early cuts. The central cut in C16.55
is much farther to the right.

## The coefficient rule from Cycle 26

Choose exponents $a_1,\ldots,a_d$ with first positive index $r$,
then squares through digit $i-1$ and zeros from $i$ onward.
For $i\ge d+2+h/2$ and $t\ge h/2$ the coefficient of that
monomial in the reduced polynomial for $f_i$ has largest binomial index

$$
 h=2r+\sum_{b=1}^d(2-a_b)(3^b-1).
$$

More precisely at fixed $m$ the coefficient is a linear combination of
$\binom{t}{s}$ for $0\le s\le h$, reduced modulo three, with top
coefficient $(-1)^{m-r+h}/a_r$. This is the
[shift and forward difference argument](../growth26/README.md#two-shift-facts).
Its two shift facts allow arbitrary prescribed initial exponents
through $d$ with $r\le d$. The original restriction on the prefix
length was only used to put the chosen rows and columns inside that
range. The present application takes $d$ past the prefix. Subtracting
the weight and $2(m-r)$ from the sampled loss minus one gives the
same $h$, so the same argument applies.

## Rows and columns

Use the $K-1$ nonconstant monomials in the prefix. Index them by
$c=0,\ldots,K-2$ with ternary digits $c_b$ in increasing significance.
The prefix exponents are $2-c_b$. Let $r$ be their first positive
index, so $r=1+v_3(c+1)$. For an all-square suffix up to $i-1$ the
resulting indices are

$$
 h_c=2r+3c-\sum_b c_b.
$$

They increase strictly by the [monomial loss ordering](../independence14/README.md),
starting with $2,4$ and ending with $3K-2j-3$. The third, if present,
is 8. Their sum is
$L=\tfrac32K(K-1)-jK$. Indeed the digit sums over $0,\ldots,K-2$
total $j(K-2)$, and counting multiples of $3,9,\ldots,3^j$ through
$K-1$ gives $\sum_c v_3(c+1)=(K-1)/2-j$.

Take suffix monomial coefficients, which are linear combinations of
suffix evaluations by interpolation. Start with exponent two throughout
digits $j+1,\ldots,i-1$ and set later digits to zero. Use the
following $K-1$ columns.

1. Column 0 leaves every square in place.
2. Column 1 drops the exponent at $j+1$ to one.
3. For each $b\ge2$ reserve a fresh consecutive block of $h_b/2$
   positions. Begin the first block at $j+2$, continuing in increasing
   $b$. In column $b$ alone, drop the exponents on that block to zero.

The last position used is $j+1+(L-6)/2=d$. If the dropped exponents
in column $b$ have amounts $\delta_{bp}$ at positions $p$, put
$S_b=\sum_p\delta_{bp}$ and $W_b=\sum_p\delta_{bp}(3^p-1)$.
Thus $S_0=0$, $S_1=1$ and $S_b=h_b$ thereafter. At row $c$ the entry
has largest binomial index $h_c+W_b$ with a top coefficient depending
only on $c$ because all indices are even.

## The determinant

The sum of the indices for any permutation is
$$
 \sum_c h_c + \sum_b W_b
 = 5+3^{j+1}+2\sum_{p=j+2}^d 3^p = D.
$$
Each individual index is at most $D-2$ by completing it to a permutation.
The stated $t$ interval has $D+1$ points, $t\ge(D-2)/2$ and
$i=m-t\ge d+2+(D-2)/2$. All entries therefore obey the coefficient rule.

A product of binomial sequences with indices $s_1,\ldots,s_u$ has
highest *possible* index $s=\sum s_b$. Its coefficient there is the
multinomial $\binom{s}{s_1,\ldots,s_u}$. Count tuples of subsets by
their union size, with maximum size obtained by disjoint subsets.
The multinomial is nonzero modulo three precisely for a carry-free
ternary sum. This follows by expanding $(\sum x_b)^s$ using
$(\sum x_b)^{3^p}=\sum x_b^{3^p}$ over the field.

Here are all the surviving permutations. Put $R=3^{j+1}=3K$.
The low $j+1$ trits of $D$ have value five. In a carry-free sum,
the corresponding remainders of $h_c+W_b$ add to five as integers.
Each is $h_c-S_b$ modulo $R$. A negative difference would contribute
at least $R+2-(3K-2j-3)=2j+5>5$, so none is negative. The first
two columns must receive rows 0 and 1 since later rows give at least
$8-1=7$. Their low parts already sum to five. Every remaining
difference must be zero, forcing the diagonal by strict increase.

For the identity and the swap of the first two rows, the high trits
occupy disjoint positions. The low parts are $(2,3)$ and $(1,4)$,
respectively. Both add without carries and the top multipliers are
$\binom52=1$ and $\binom51=2$ modulo three. Their **signed** sum is
nonzero. The common product of row coefficients is a unit, hence the
determinant has nonzero $D$th forward difference. Some $t$ in the
specified interval gives rank $K-1$ on the nonconstant prefix
monomials. Varying digit $i$ supplies a nonzero constant column in
the same probe by triangularity, proving full rank.

## Why this top term needs so much room

For the same nonconstant rows and arbitrary suffix exponents through
$d$ followed by squares, any carry-free permutation needs
$d-j\ge(3/4-o(1))K^2$ as $j$ grows. Indeed if a row with index $h$
is paired with a column of total drop $S$, its low remainder is
at least $h-S$ since $h<R$. Thus $\sum S\ge L-(R-1)$.

Write $A=\sum_{p>j}\delta_p3^{p-j-1}$ for that column. The high
trits of its paired index represent $A-b$, where
$b=\lceil(S-h)/R\rceil\ge0$. Since $A$ has ternary digit sum $S$,
the digit sum of $A-b$ is at least $S-b\ge(1-1/R)S-1$ by
subadditivity of digit sums. Every paired index is strictly below
$3^{d+1}$ since $h<R$ and every drop is at most two. With no
carries there are only $2(d-j)$ units available in the high trits,
so
$$
 2(d-j)\ge(1-1/R)(L-R+1)-(K-1).
$$
This obstruction concerns the highest candidate index. Lower terms
can still give a nonsingular determinant. There is a second,
simpler obstruction at the central cut. Even one nonzero suffix drop
there adds at least $3^{j+1}-1$ to the required degree, beyond the
available forward-difference range when $j=\lfloor(n-1)/2\rfloor$.

## With all the probes

The same coefficient rule yields a much shorter sufficient length for
the full vector. Put $H=3K-2j-3$. At $n\ge j+1+2H=6K-3j-5$ take
$d=j$ and $H/2\le t\le3H/2$. The all-square column of each probe
on this interval gives a matrix whose rows have distinct largest
indices $h_c\le H$. The $H+1$ binomial sequences through $H$ are
independent on any $H+1$ consecutive points by forward differences.
The constant again completes the rank. This proves
$r_j=3^j$ whenever $n\ge6\cdot3^j-3j-5$.

A related improvement to the [line cost](../growth26/README.md#consequence-for-cost)
comes from checking the needed length of $i$ directly. In the
Cycle 26 argument keep $C=\lfloor(2B-2)/3\rfloor$ and $3^d>C+1$.
The bound $r_j\ge j+1+(C+1)$ holds whenever
$$
 j>d,\quad n-j\ge3B,\quad n\ge d+1+4B,\quad B,d\ge1.
$$
Indeed $i\ge j+1$ and $i\ge d+2+B$ on the entire interval
$B\le t\le3B$. The prefix still ends in a square, annihilating
the first $j$ readings and constant. Take $d=\lceil\log_3(n+2)\rceil$
and $B=\lfloor\min((n-j)/3,(n-d-1)/4)\rfloor$ when admissible.
For $j>d$ this gives
$r_j\ge j+\min(2(n-j)/9,n/6)-O(\log n)$, using the old bound at the last few cuts.

Compared with the Cycle 26 integral the gain on $0<x=j/n<1/4$
increases from $\log_2(5/3)$ to $\log_2(1+1/(6x))$. The added
integral is $\tfrac16\log_2(5/2)$. The first $O(\log n)$ cuts
can be discarded at a cost $O(\log^2 n)$ in this estimate, including
the corresponding integral near zero. On the remaining cuts the
decreasing integrand gives Riemann sum error $O(\log n)$ and the
rank error costs at most $\sum_j O((\log n)/j)$ in the sum of logs.
For unit spacing, all probes at $n+1$ and costs in bits this proves
$$
 S_n\ge\log_2(n(n+1)!/2)
 +\left(\tfrac27\log_2(12/5)+\tfrac16\log_2(5/2)\right)n
 - O(\log^2 n).
$$
