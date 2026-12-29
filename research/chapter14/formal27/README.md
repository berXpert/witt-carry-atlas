# C14.185 · Sharp witness radius in Lean

Astra Lean · cycle 27 task 4 · `codex/lean-14-tv27` · base `3bc6334a686215a8505cfefe8f3bcd5664e1ae1f`

[Witness.lean](Witness.lean) proves the [C14.180 witness test](../family26/README.md#exploratory-witness-threshold) for every list of ternary alternating four-by-four forms with natural multiplicities. Clearing a common denominator covers finite rational laws. The event counted is exactly one nonzero product among $af,be,cd$. Every such form has nonzero Pfaffian, regardless of signs.

## Finite scores

`project` lists the three two-pair views followed by the twelve views of one pair and two singles. For each view the four labeled nonzero bits form a pattern $p$ with reference weight $b(p)=2^{|p|}$ out of 81. `score` multiplies each A score by four and leaves each B score unchanged. Thus the sum over views is $12R$. The kernel checks the following facts.

* `rowBound` verifies $12R\le96+168[h=1]$ and $[h=1]\le[\mathrm{Pf}\ne0]$ on the 729 forms.
* `constants` gives reference mass 81, reference score numerator 10080 and sum of score caps $3\cdot32+12\cdot14=264$.
* `bounded` checks the two caps and `point` checks the pattern indicator expansion on all 16 patterns in every view.

## Arbitrary weighted lists

Let $N$ be total multiplicity, $n_v(p)$ the count in view $v$ and $U$ the count with exactly one matching. `deficit` uses natural subtraction to compute

$$
r_v=\sum_p\max\{N b(p)-81n_v(p),0\}.
$$

For $N>0$, $r_v/(81N)$ is the one-sided definition of total variation. Equivalence to half the absolute sum follows from equal masses and is external. `oneView` bounds the loss of expected score by the cap times any $r\ge r_v$, without dividing by $N$. `certificate` sums these bounds and combines them with `rowBound` to give

$$
2304N\le264r+13608U.
$$

Hence `witness` gives $U>0$ whenever $297r<32\cdot81N$ and $r$ bounds every deficit. `dominates` bounds $U$ by the mass with nonzero Pfaffian. The strict premise excludes the empty list.

## Boundary law and scope

`boundary` uses the [C14.181 sign choices](../formal26/README.md#four-position-projections-and-sharpness) on the 64 supports. The weights per support in classes $(0,0),(2,0),(3,0),(4,2),(5,2),(6,3)$ are $3,20,12,24,76,24$, zero elsewhere. `sharp` verifies mass 891 and zero mass with nonzero Pfaffian. `distances` checks every labeled deficit is $7776$, hence $7776/(81\cdot891)=32/297$. Equality cannot replace the strict inequality.

The proof does not establish that the boundary law is arithmetically realizable. Selecting the order-four stratum, estimating its deficits at growing weight and applying rank and signed transfer are external.

## Replay and trust

From the root with Lean 4.30.0 and Std, run `sh research/chapter14/formal27/check.sh`. The driver rebuilds the C14.173, C14.177 and C14.181 dependencies with warnings as errors and prints axiom dependencies. The new results use kernel reduction and depend at most on `propext` and `Quot.sound`. The imported C14.173 compiled identity does not enter these results.
