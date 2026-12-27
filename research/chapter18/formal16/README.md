# Cycle 16 · Beyond the last vanishing multiplier

[Module](../../../lean/WittCarryAtlas/Binomial/Last18.lean) · [Audit](Audit.lean) · [List transport](../formal15/README.md) · [Wider law](../formal12/README.md) · [Delay witnesses](../delay15/README.md)

Base `42fbe51b15cd573f9f7675d1b48250d24b95b954`. All cutoffs are
exclusive. A class is taken modulo cubes and the indicated power
of $t$. A noncube degree means a degree prime to three.

## The index and the bound

Start with the [response hypotheses](../formal13/README.md) at
$M=3m$, trits $x,\beta$, then append $L$ nonzero pairs. Each pair
$(a,b)$ updates $\beta$ by subtracting $a$. The function
`lastIndex` returns the last zero-based index $k$ at which the
updated trit equals $-b$. The lemmas `no_hit` and `locate` prove
the no-hit case and extract a suffix without a further hit.

If the function returns $k$, `last_zero` gives zero class below
$$
H=17m-1+15m(3^L-1)+2m(3^k-1).
$$
The theorem `word_last_zero` specializes this to any number of
initial zeros and five units $c,a,b,d,e$, with $m=3$, $x=-c$ and
$\beta=c-a-d$. There are no additional starting assumptions there.

## What to read next

The theorem `last_window` combines the wide law at the selected
pair with the leading law on its suffix. Set $r=m3^k$. At the word
immediately **before** this pair take $P=A^2$, $B$ the second
response and form
$$
Q=aP^2-b(B-aP)^2.
$$
Write $v$ for the remaining list, $D=18r+45r(3^{|v|}-1)$,
and $s$ for $x$ times the product of its leading multipliers.
Then $s\ne0$ and $H=29r-1+D$. Lean proves
$$
[Q]_{29r-1}=0,\qquad
[E_{\rm final}]_{H+4r}=s t^D[Q]_{33r-1}.
$$
Inspect the noncube degrees $i$ in $[29r-1,33r-1)$. If the first
nonzero coefficient is $Q_i$, the final first noncube term has
degree $i+D$ and coefficient $sQ_i$. If none occurs the class
vanishes below $H+4r$. The lemmas `detect` and `first_survivor`
give these tests for any representatives satisfying the shifted
class identity. They do not assert that this window contains a survivor.

**Sufficient input.** For each of $P,B$ retain every coefficient below
$18r$, and only noncube degrees from $18r$ to $21r-1$ exclusive.
The lemmas `data_iff` and `sufficient` justify arbitrary completion
of the omitted coefficients. In a square difference, the difference
factor has order at least $18r$ and agrees with a cube below $21r-1$.
The sum factor has order at least $12r$ and agrees with a cube below
$15r-1$. Both error products vanish below $33r-1$. These are sufficient
windows without a claim of minimality or a count of optimal probes.

## Specialization at 101578

Prefix the two [cycle 15 words](../delay15/README.md) with any number
of zeros. After the common 15 units `211112122112121` the trits are
$1,0$ and $r=729$. The discrepancy uses final trit 1 in both cases.

* **Ending 1112.** The last hit is at index 6. The theorem
  `opposite` proves zero class below 102788, unconditionally.
* **Ending 1111.** The last hit is at index 5. The window is
  $[99872,102788)$, with $D=78732$ and $s=-1$. Use $a=b=1$ at the
  common stem. The theorem `at101578` proves that the first noncube
  coefficient is $-1$ at 101578 exactly when the first noncube
  coefficient of $Q$ is $1$ at 22846. Here the two input cutoffs
  are 13122 and 15308. Evaluating that inner test is separate from
  the equivalence. This does not assert uniform attainment over
  all initial-zero counts or maximality across other words.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Last18
lake env lean ../research/chapter18/formal16/Audit.lean
```

The targeted build passed. All 15 audited declarations reported
only `[propext, Classical.choice, Quot.sound]`.
