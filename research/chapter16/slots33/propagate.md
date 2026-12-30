# Passing odd witnesses to earlier cuts

Vela · C16.55 · Written arguments from 2a3fb9d85b97a0305ad905b4466570ab861bfaf9.

At a fixed word length the same frozen opposite differences at
successive cuts have compatible tests. A single lost dimension at the
larger cut cannot cost a dimension at **any** earlier cut. There is
also a one-half criterion using only odd tests if the cut may move
a sublinear distance to the left.

## Finite transfer of defects

Let F and H be two ternary functions of the same ordered digits.
Extra suffix indices are harmless. Use all evaluations, with cut k
after k digits, and take the fixed prefix differences $P_k$ from
[the freeze](FREEZE.md). Write $F_k,H_k$ for the projected matrices,
$s_k=(3^k-1)/2$ and $e_k=(3^k+1)/2$. Define
$$
 G_k(F\mid H)=r(F_k|_{\ker H_k})
 =r([F_k;H_k])-r(H_k).
$$
With $j=k+l$, we have
$$
\begin{aligned}
 e_l(s_k-G_k(F\mid H))&\le s_j-G_j(F\mid H),\\
 e_l(2s_k-r([F_k;H_k]))&\le 2s_j-r([F_j;H_j]).
\end{aligned}
$$
The first includes ordinary projected rank by taking H zero. With
F equal to U and H equal to V or U+V it covers the two kernel gains
of the [signed components](../oppositerecurrence/README.md). All
dimensions here are over $\mathbf F_3$.

**Proof.** Use ternary interpolation independently on the two sides of
the cut. On k trits, the reduced monomials of odd total degree form a
basis of the odd functions, since reversal of every sign has eigenvalue
$(-1)^{\sum a_b}$. There are $s_k$ odd and $e_k$ even monomials by
expanding $(2-1)^k$. Evaluation differences on the chosen representatives
give another basis of the dual of the odd space. Thus odd coefficient
rows replace the projected rows by an invertible row operation.

A relation at cut k for the first inequality consists of weights on
the odd rows of F whose combination belongs to the span of the odd
rows of H. The space of such F weights has dimension $s_k-G_k$ by
rank-nullity modulo the latter span. Fix any even-total-degree
monomial on the next l positions, allowing any even number of linear
exponents. Extract its coefficient in this relation on both sides.
Every resulting prefix row is odd at cut j. The same F weights,
now supported on this one tail exponent string, are therefore a
relation at j. These injections have disjoint supports for all $e_l$
choices. This proves the first inequality. Apply the same operation
to ordinary dependencies of the combined row list to get the second.

**Producing the earlier witnesses.** Start with suffix combinations at
j whose H outputs have vanishing odd part and whose odd F outputs span
dimension $s_j-d$. For each combination and each even tail exponent,
take the tensor product of the coefficient extractor on those l digits
with the given suffix combination. These are legal inputs at k. The odd
H outputs still vanish. The projection onto the $s_k e_l$ coordinates
with odd first part and even tail loses at most $s_j-s_k e_l$
dimensions. If the resulting outputs at k span dimension b, this
projection has dimension at most $b e_l$. Hence
$$
 b\ge s_k-\lfloor d/e_l\rfloor.
$$
Elimination selects independent outputs, then dual odd tests give a
diagonal witness matrix. This construction can change the suffix
combinations. It gives no claim about a prescribed monomial family
at the earlier cut.

The same argument applies if a suffix is first restricted to a common
subspace on the positions strictly after j. Keep that restriction when
passing to k. Across **different word lengths** the underlying functions
change. The [nested minor experiment](WITNESSES.md) tests that separate
question directly.

## How much can parity hide?

Use **unprojected** cut j matrices for the starting rank R. This
time take R to be the row rank of F **modulo** the row span of H.
The ordinary scalar case is H zero. Then for $0\le l\le j$,
$$
 R\le G_j+\sum_{a=1}^l 2^{a-1}G_{j-a}+2^l e_{j-l}.
$$

Choose R interpolated prefix exponent rows of F independent modulo
all the H rows. Among those with the same trailing $j-b$ exponents
and odd degree through b there are at most $G_b$. Indeed a dependence
modulo odd H rows at b would give one modulo H at j by extraction
of those trailing exponents. Group the R rows by the **last** odd
partial sum in positions $j-l,\ldots,j$. If last odd at $j-a<j$,
the next trit must be 1 and the remaining $a-1$ trits can each be
0 or 2. With no odd partial sum there are only $e_{j-l}2^l$
possibilities. This proves the inequality.

It follows that the [one-half limit](../central/limit.md) for the
ternary numeric vector is **equivalent** to the following statement.
For every sufficiently large n there is one reading $i=n-o(n)$ and
one cut $b\le j=\lfloor(n-1)/2\rfloor$ with
$$
 j-b=o(n),\qquad r(P_b M_i)=3^{j-o(n)}.
$$
Here $M_i$ is the full scalar reading table at b. For necessity,
choose a high-rank scalar at j by the one-cut criterion, H zero,
$d=j-\log_3 R=o(n)$, and
$l=\lceil (d+1)/\log_3(3/2)\rceil$. For large n this fits within j.
The last term above is at most $3^j(2/3)^l\le R/3$. The other
weights sum to $2^l$, so one of those odd ranks suffices. Conversely
the unprojected scalar rank at b is at least the projected rank.
Moving the cut back to j costs a factor at most $3^{j-b}$, proving
the criterion. Additive constants and the final digit's constant
slope disappear on opposite differences for a later reading.

The argument also passes an already large unprojected **kernel
gain** at j to a projected gain at a nearby cut. Conversely any such
projected gain bounds the rank of the projected sum from below. We
do not infer that a large sum has a large gain. Even F and H equal
can give full sum rank with zero gain in characteristic three.

One cannot force the exact central odd rank by dimension alone.
Take an arbitrary interpolated scalar table with a distinct unit
vector on each even prefix monomial and zero on all odd ones. It
has rank $e_j$ and projected rank zero. This is a general tensor
example, with no claim that it arises from the Witt recurrence.

## Many cuts for the same reading

Here is a quantitative form for $R>0$. It concerns overlapping
prefix tests, complementing the [disjoint tests](../pencil29/local.md).
Write $x_+=\max(0,x)$. Then
$$
 \sum_{b=1}^j
 \left(\frac{s_b}{3^b}-\frac{3^{j-b}G_b}{R}\right)_+^2
 \le \frac98\ln(3^j/R).
$$

Sample uniformly from the R independent exponent rows used above.
Let $p_b$ be the probability of odd degree through b, $p_0=0$.
Grouping by trailing exponents gives $p_b\le 3^{j-b}G_b/R$.
Given the preceding trits, a fresh **uniform** trit makes the new
parity odd with probability $1/3$ or $2/3$ according as the old
parity was even or odd. Write $z_b=p_b-(1+p_{b-1})/3$. Conditional
relative entropy from a uniform trit is at least twice the squared
change in the conditional odd probability. Indeed grouping by new
parity only drops relative entropy, by the log-sum inequality, and
binary relative entropy as a function of its first argument has
second derivative at least four and minimum zero at equality.
Average over the history and use convexity of the square. Summing
by the entropy chain rule gives
$2\sum z_b^2\le j\ln3-\ln R$.

The uniform odd probabilities $s_b/3^b$ obey the same recurrence
with all $z_b=0$. Hence the difference from $p_b$ is a convolution
of $-z_b$ with the weights $1,1/3,1/9,\ldots$. By the triangle
inequality for the Euclidean norm its norm is at most $3/2$ times
the norm of z. This proves the claim.

For $R=3^{j-o(n)}$ and central j, all except $o(n)$ of the cuts
$1\le b\le j$ therefore have
$G_b\ge (1/2-o(1))R/3^{j-b}$. For example use tolerance
$((1+\ln(3^j/R))/n)^{1/4}$ and discard also the first
$\lceil\sqrt n\rceil$ positions. This is a conditional implication.
It gives no starting estimate for the actual R.
