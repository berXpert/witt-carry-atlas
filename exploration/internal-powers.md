# Do internal powers of three ever lead?

[Scalar coefficients](scalar-bounds.md) · [Near-equality family](power-boundary.md) · [Checks](internal_powers.py) · [Research log](../DISCOVERIES.md)

**Finding.** The internal coefficient sometimes cancels. In every case tested its degree was already too late to lead. The all-length calculation covers source degrees through 243. The [growth follow-up](growth.md) relates the two bounds to a zero rise, and its [larger calculation](growth-checks.md) extends displacement through 486. The unrestricted growth bound below is a conjecture. These are research results outside the Lean audit.

## What was counted

Write $w=x_1\ldots x_n$ in reading order, $x_0=1$, $U_0=t$ and $U_i=A(x_1\ldots x_{i-1})$ for $i>0$. The [normalized recurrence](residuals.md) unrolls to
$$
A(w)\equiv P_{n+1}(t)-P_n(t)-\sum_{i=0}^n D_{n-i}(x_i,U_i),\qquad P_j(t)=t^{3^j}/3^j.
$$
The comparison is additive modulo $3\mathbb Z_{(3)}$ using compatible integral lifts. For $x_i\ne0$ and $n-i=2s\ge4$, the second surviving [scalar term](scalar-bounds.md) contributes **positive** $U_i^{3^{s+1}}$ because the update subtracts $D_{2s}$. The row $2$ skips degree 9. We track these particular terms in the final unrolled equation, holding earlier genuine responses fixed. No claim is made that these account for every source of a pure power.

There are two distinct tests.

* The first possible degree of this term is $M_i=3^{s+1}o(U_i)$. Is $d(w)<M_i$? If so, even the lowest term is displaced.
* At a fixed target $3^k$, sum the individual contributions $[t^{3^{k-s-1}}]U_i$ for $s+1\le k$ by Frobenius. This includes coefficients above the leading one. Compare the sum with the actual output coefficient. Only this selected part is separated. Other rational terms are combined before reduction.

For four digits the only tracked contribution is $+t^{27}$ from $x_0$. Three actual words show every possibility.

| Word | First order | Tracked term at 27 | Remaining sum | Final coefficient |
|---|---:|---:|---:|---:|
| `1011` | 12 | +1 | 0 | +1 |
| `1021` | 8 | +1 | −1 | 0 |
| `1022` | 13 | +1 | +1 | −1 |

There is also exact cancellation **between** tracked sources. For six digits at 81 the sum is $1+\mathbf1_{x_2\ne0}x_1$. Indeed $[t^3]U_2=x_1$ by $A(x_1)=B(\emptyset)-x_1 A(\emptyset)^2$ for a unit, with the zero case following from $o(B(\emptyset))=4$. Every six-digit word starting in `21` or `22` therefore loses both contributions in the sum. The actual coefficients for `211110`, `211111` and `211112` are $0,+1,-1$ respectively. This identity also cancels the first two such sources at $3^{s+1}$ for length $2s\ge6$ with the same prefix. Later sources can still contribute.

## Exhaustive measurements

All 797,161 words of lengths 0 through 12 were traversed with zeros retained and coefficients computed through 2,187. **All 2,657,205 eligible word and source combinations had $d<M_i$.** The largest $d/M_i$ was $145/162$ at `21112221`, $i=4$, where $o(U_4)=6$. The maximum first order was 1,297. No order overflow was used.

Each row counts words with at least one nonzero tracked contribution at that target. The first column counts cancellation within the selected sum, regardless of the final coefficient. The other three columns partition the cases with nonzero sum by the final coefficient.

| Target | Tracked sum zero | Final zero | Same as sum | Opposite to sum |
|---:|---:|---:|---:|---:|
| 27 | 0 | 462 | 382 | 533 |
| 81 | 1,134 | 5,235 | 4,974 | 4,938 |
| 243 | 17,658 | 40,675 | 40,370 | 40,536 |
| 729 | 112,428 | 140,014 | 138,813 | 138,404 |
| 2,187 | 206,388 | 171,678 | 172,281 | 171,930 |

A separate calculation uses the [order graph](../ternary/orders/README.md) to allow **arbitrary prefix length**. For each source digit, maximize the first order over all following $2s$ digits by taking the maximum of the three successor values at each step. When $M_i\le243$ all resulting maxima are exact. The overflow label 244 would fail the test.

| Scalar exponent | Initial source maximum | Unit source maxima by input order |
|---:|---:|---|
| 27 | 15 | $1\mapsto18,\ 2\mapsto45,\ 4\mapsto90,\ 5\mapsto90,\ 6\mapsto145,\ 8\mapsto180$ |
| 81 | 45 | $1\mapsto54,\ 2\mapsto145$ |
| 243 | 145 | $1\mapsto162$ |

## A sufficient pair of local inequalities

Set $Q(\emptyset)=2$. For a unit-ending word use $Q(w)=\min(2d(w),e(w))=\min(d(w1),d(w2))$. At a zero use
$$
Q(v0)=2\min(d(v),e(v))=2\min(d(v),d(v0)).
$$
The equalities follow from the two digit rules including ties. Always $Q(w)\le2d(w)$. Retaining the order before a zero matters. For `2020202` the naive scale is 32. Two more digits `20` give `202020220` with $(d,e)=(61,144)$. The naive scale 122 would exceed $3\cdot32$. The corrected scale is 96.

**Conjecture.** For every prefix $v$ and any digits $a,b,c$,
$$
Q(vab)\le3Q(v),\qquad 2d(vabc)<9Q(v).
$$
These hold in 265,716 two-step checks through length 11 and 797,148 three-step checks through length 12. The second bound approaches equality in the [family ending in 111](power-boundary.md). In the graph, attaching the incoming scale produces 1,448 reachable states. All 6,282 two-step checks starting at $Q\le81$ and 12,177 three-step checks at $Q\le54$ pass, covering arbitrary lengths at those scales. Capped inputs above the limits are excluded. Every accepted output is below the cutoff or equal to 243 with an exact label.

**Implication for every exponent.** An interior source with prefix $v$ has $2s+1$ digits left including the source. Apply the first bound $s-1$ times, then the second once. This gives
$$
d(w)<(9/2)3^{s-1}Q(v)\le3^{s+1}d(v)=M_i.
$$
For $i=0$ the length is $2s$ and $Q$ after one digit is at most 4. This gives $d(w)<(9/2)3^{s-2}\cdot4=2\cdot3^s<M_0$. Thus the two inequalities suffice to displace every tracked monomial, including contributions from higher input coefficients.

### Where a proof could fail

Here is a conditional reduction using the [pre-exception transition table](../ternary/divisibility/witt-divisibility.md#2-induction-before-an-exceptional-step). Assume those transitions and exclude a zero rise to at least $3h/2$ at $d=e=h$. For a unit-ending word put $P=\min(3d,2e)$, at the empty word put $P=4$, and at $v0$ put $P=\min(4d(v0),3e(v))$. The table gives $P(wb)\le3Q(w)$ and $Q(wb)\le P(w)$.

* In state R after a unit, the next unit gives the two bounds by the table's $m'\le n,\ n'\le3m$ with $P=3m,Q=n$. On zero use $P'\le\min(4d,3e)$ if $e\ne d$, and $P'\le3e$ at equality. Also $Q'=2\min(d,e)$.
* In C and O the scales are $4d,2d$. A unit gives $2d,4d$ as the new orders. A zero preserves $d$ and these scales. For O this uses $e=3h>2d$.
* In E set $h=e(v)$ for the preceding unit-ending word $v$. The scales are $\min(4d,3h),2\min(d,h)$. A unit doubles $d$ and gives $Q'=\min(4d,3h)$ even if the two terms tie. Thus $P'\le6\min(d,h)$. A zero preserves $d$ and gives scales $4d,2d$, allowed since $d<3h/2$.

This proves the two-step bound under the stated assumptions. It also gives $P(vabc)\le9Q(v)$. Whenever the endpoint has $d<e$ one has $2d<P$, including in E by $d<3h/2$. The remaining endpoints have $d\ge e$. A sufficient additional condition there is that the last three digits follow a prefix with $Q(v)=2d(v)$ and the endpoint has $d(vabc)<9d(v)$. For descending endpoints this connects directly to the [proposed suffix classification and upper bound](descending.md). Equal endpoints need separate attention. These reachability assumptions remain open.

## What happens to the higher difference coordinates?

The [fourth and seventh discrepancies](six-seven.md) have a different origin. In the update of the difference row, coordinate $j$ becomes the old coordinate $j+1$ plus a polynomial in lower coordinates. This follows from the shift formula and triangular Witt addition. Replacing $r_j$ by $r_{j-2}^3$ with lower entries fixed therefore changes no earlier readout, and the original minus modified readout after exactly $j$ digits equals $r_j-r_{j-2}^3$ for **any** such suffix. The modified row is an algebraic comparison and need not be reachable.

At `1022` the two discrepancies start at 54 and 486, both with sign $-1$. These are $27m$ and $243m$ with $m=2$. Their effects are displaced in every continuation at first arrival.

| Appended digits | Continuations | Maximum first order | Final coefficient counts at the discrepancy degree, $0,+1,-1$ |
|---:|---:|---:|---|
| 3 | 27 | 36 | 9, 5, 13 |
| 6 | 729 | 279 | 252, 231, 246 |

There is a short argument for three steps. Suppose $d>e>0$, $o(C)>3e$ and $o(D)=3e$. After any digit $d_1=e$, $o(B_1)>3e$ by the one-digit formulas, and $C_1$ agrees with $D$ through $3e$. For the latter, expand $p'_2=p_3-D_2(b,A)$ in normalized ghosts. The correction starts above $3e$ and every divided power beyond the indicated coordinates starts higher. After the second digit $d_2=e$ for zero or $2e$ for a unit, and $B_2$ agrees with $D$ through $3e$ by the same one-digit formulas. The third digit therefore gives $e,2e,3e$ with multiplicities $3,12,12$. In particular $9e/2$ is always displaced under these hypotheses. The six-step row is a finite check.

## Reproduction

Run from the repository root with Python 3, GMP development headers and GNU C++17. The tree generator lifts integer ghosts, shares each prefix and obtains both final unit children using the exact square rule. The audit compares every first order with the capped graph and cross-checks selected rows against the independent Python ghost implementation. The stream uses the cutoff plus one for overflow, which the full scan rejects.

```sh
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/power_tree
/tmp/power_tree 12 7 > /tmp/powers12
python3 exploration/internal_powers.py /tmp/powers12
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/fast_suffix
python3 exploration/power_boundary.py /tmp/fast_suffix
python3 check.py
```

Running `python3 exploration/internal_powers.py` alone checks the graph and examples. The unrestricted missing-power conjecture remains open. A term at a pure power can also arise from other scalar exponents, products or a cancellation exposing a later coefficient.
