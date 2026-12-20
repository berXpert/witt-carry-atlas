# Which second orders occur below twice the first order?

[Milestone 07 handoff](07.md) · [Earlier argument](../ternary/divisibility/witt-divisibility.md) · [Scale definitions](growth.md) · [Witness code](tie_spectrum.py) · [Window audit](five_windows.cpp)

**[Verified in Lean](../lean/STATUS.md#milestone-07-results).** The proofs use the five strict comparisons below. The [finite checks](#checks-and-scope) remain independent. Call a word safe if no prefix has the form $v0$ with [exceptionalStep](../lean/WittCarryAtlas/Ternary/TwoZeros.lean) at $v$. This includes the stem immediately before a first exceptional zero. A unit is 1 or 2. All depths are positive finite integers by 04f.

## The proposed equality of sets

Let $\mathcal T$ consist of depths $p$ of safe unit-ending ties $(p,2p)$. Let $\mathcal L$ consist of second orders of safe words with $e<2d$. Then
$$
 \boxed{\mathcal L=3\mathcal T.}
$$
Every value on the left also occurs at the **specific** pair $(2p,3p)$. The required tie can be chosen no longer than the original word. The converse is immediate from 06.2. Decline the trigger at a unit-ending tie. This adds one unit so it preserves safety.

For instance, 101101 gives $(26,36)$. The construction below gives 100121 with $(12,24)$, and declining at that tie gives 1001211 with $(24,36)$. The tie witness need not be a prefix of the starting word.

The proof has two ingredients. First recover the exact scale two positions earlier. Then show that every such scale is itself a tie depth. Without any exception anywhere, the word restriction can be dropped. Existence of an exceptional step remains open.

## 1. Propagate two integers first

Use the [growth study](growth.md) conventions. Write $x=d(w),y=e(w)$.

| Word type | $P$ | $Q$ |
|---|---:|---:|
| Empty | $4$ | $2$ |
| Unit-ending | $\min(3x,2y)$ | $\min(2x,y)$ |
| $v0$ | $\min(4x,3e(v))$ | $2\min(d(v),e(v))$ |

For a safe input and unit $b$, the targets are
$$
 (P(wb),Q(wb))=(3Q(w),P(w)),\qquad
 (P(w0),Q(w0))\le(3Q(w),P(w))
$$
componentwise. The numerical inequality also holds on entry to an exception. Maintain this refinement of the 06.1 state after zero or at the empty word.

| State | Parameter restriction | $(P,Q)$ |
|---|---|---|
| C | none | $(4x,2x)$ |
| E | $2x<3h$ | $(\min(4x,3h),2\min(x,h))$ |
| O | $h<x,\ 2x<3h$ | $(4x,2x)$ |

Use a disjunction with explicit data about how the state was reached. The state predicates need not be disjoint.

* R to unit follows by splitting the [06.2 table](../lean/WittCarryAtlas/Ternary/RunTransitions.lean) at $2y=3x$ and $y=2x$. Even an arbitrarily high unit cancellation gives the same scales.
* R to zero with $2y\ge3x$ gives C at $x$. Otherwise it gives E with $h=y$. Unequal orders give the minimum, and at equality safety gives the strict bound on the new depth. In either case $P'\le3Q$ and $Q'\le P$ by the definitions.
* C and O give a repeated-digit tie on a unit. A zero gives C at unchanged depth, using $3h>2x$ in O.
* E with $x\le h$ gives first order $2x$ on a unit and second order $3h$ if $3h<4x$, at least $4x$ otherwise. On zero it gives C at $x$.
* In E with $h<x<3h/2$, [stateE.left](../lean/WittCarryAtlas/Ternary/GapOpen.lean) already gives $d'>2h$ and $e'=3h$ on a unit. This is enough for $(P',Q')=(6h,3h)$. On zero, stateE.large gives $e>2h>x$, hence depth $x$ is preserved. The new state is O with $P'=4x<6h$ and $Q'=2x<3h$.

In particular there is no need to assume $e>2x$ in the last E case to start the scale induction. That is the one case where more precision will be needed later. Both scales are even by simultaneous induction. On zero use $Q'=2\min(x,y)$. If $y<2x$ then $y$ is even at a unit-ending input by $Q=y$. For C or O the new $P'$ is $4x$, and the same holds after E by the cases above. At an R input with $y\ge2x$ we also have $P'=4x$.

## 2. Five additional comparisons suffice

Write $a_j$ for wordGhost. Use the actual [rowAgree](../lean/WittCarryAtlas/Ternary/RowAgreement.lean) API. An entry $B_j$ below asks for rowAgree at every natural cutoff $N$ with $2N<B_j$. This compares $a_{j+2}(t)$ to $a_j(t^3)$ modulo the additive subgroup $3\mathbb Z_{(3)}$. There is no rounding ambiguity.

| $j$ | $B_j$ | Where requested |
|---:|---:|---|
| 0 | $3P$ | Unit-ending only |
| 1 | $9Q$ | All safe words |
| 2 | $9P$ | All safe words |
| 3 | $27Q$ | All safe words |
| 4 | $27P$ | All safe words |

The old bound $B_5=81Q$ is free. The second component of [windows](../lean/WittCarryAtlas/Ternary/RowWindows.lean) at $k=2$ gives the actual inclusive cutoff $48Q$ in R, $96x$ in C, $96h$ in E, and $192h$ in O. These suffice since $Q=2x$ in C, $Q\le2h$ in E and $Q=2x<3h$ in O. In fact the same estimates give the common inclusive cutoff $48Q$ in all four cases. Thus there is no new infinite family to maintain.

For the induction, $B'_j\le B_{j+1}$ by the scale updates. Apply rowAgree.shift. On a unit, $P'\le6x$ and $Q'\le4x$. The five strict cutoffs for $N$ are bounded by $(9,18,27,54,81)x$ respectively, within the 06.1 tripling estimates. On zero omit index zero and use $P'\le4x$, $Q'\le2x$ to obtain $(9,18,27,54)x$ for indices 1–4. The zero-digit limits there are $(9,27,81,243)x$. The empty word uses rowAgree.initial at indices 1–4 with the same bounds for $x=1$.

### The missing estimate, including the first exceptional edge

At a safe unit-ending stem with $x=y=h$, the first comparison has $P=2h$. Thus $a_2$ vanishes strictly below $3h$, as $a_0(t^3)$ does. On appending zero the new $a_1$ also vanishes below $3h$ by zero_cost_low. Since $d(w0)\ge h$, the strict row-one comparison with B gives
$$
 \boxed{e(w0)\ge3h.}
$$
This argument uses safety only at the stem. It also works if the zero just appended is exceptional. In particular every safe zero-ending word has $e>2d$. For E with $x>h$ use the displayed estimate and $2x<3h$ at the child. The other cases use stateC.high, stateE.small or stateO.second. The empty word is C.

## 3. The exact source two digits earlier

Suppose $w$ is safe and $e(w)<2d(w)$. It must end in a unit, and a lone unit is tied. Write $w=uab$ with $b$ a unit. Then
$$
 \boxed{e(w)=Q(w)=3Q(u).}
$$
If $a$ is a unit this follows from two scale updates. If $a=0$, we know $e(u0)>2d(u0)$, so $d(w)=2d(u0)$. Hence
$$
 e(w)=Q(w)=P(u0)=\min(4d(u0),3e(u))<4d(u0).
$$
The minimum must be $3e(u)$. If $e(u)\ge2d(u)$ then $d(u0)=d(u)$, a contradiction. Thus $u$ itself ends in a unit with $e(u)<2d(u)$ and $Q(u)=e(u)$. In particular this second case is an exact tripling of a previous second order. Evenness of $Q$ gives $6\mid e(w)$.

In R with $3d\le2e$ we have $3d=P=3Q(\text{parent})$, proving that $d$ is even. If $d=e$ at a safe unit-ending word, the preceding step was necessarily cancellation from a unit-ending tie $(p,2p)$ with $d=e=3p$. Indeed a zero-ending or empty predecessor gives first order $2x$ and second order at least $\min(4x,3h)>2x$ in the E case, or a tie from C or O. In R every noncancelling move has second order strictly greater than first order. This proves the asserted entrance shape with even $p$.

## 4. Constructing a tie witness

For each safe $z$ construct a safe unit-ending tie of depth $Q(z)$ and length at most $|z|+2$ by strong induction. A tie of depth $p$ can be doubled by appending 01 or tripled by declining and appending 1. These moves are safe by the state table and the definition of an exceptional step.

| Input $z$ | Construction |
|---|---|
| Empty | Use 1. |
| Unit-ending, $e\ge2d$ | Append 01. The zero enters C. |
| Unit-ending, $e<2d$ | Construct the witness for the prefix two digits earlier, then triple it. |
| $v0$ with $d(v0)\le d(v)$ | Append 01 to $z$. The next zero gives C at the unchanged depth. |
| $v0$ with $d(v0)>d(v)$ | Write $v=ub$ as in §3. Double the tie $u$, then triple the result. |

In the fourth line the state at $z$ is C, ordinary O, or E with $x\le h$. Thus $Q(z)=2d(z)$. In the last line the rise forces $d(v)=e(v)=3d(u)$, giving $Q(z)=6d(u)$, and the witness adds four digits to $u$ in place of two. Applying the construction to $u$ in §3 produces a tie of depth $e(w)/3$ with length at most $|w|$.

## 5. Bound after the first exception

At the first exceptional zero of stem depth $h$, the child has $2d'\ge3h$. Its first positive ghost has order at least $3h$ by §2. The E data give the same absolute bound on every higher row. Positive even indices start at $3^k h$ for $k\ge1$, and the odd family for $k\ge1$ is strictly above $2h\cdot3^k$.

This absolute bound persists. Each positive row shifts a positive row, and its cost starts no earlier than $2d'$ for either digit type. Below $3h$ the first positive row agrees with B since $3d'>3h$. The exact append formulas keep $2d''\ge3h$ and hence preserve the induction. Thus every subsequent second order is at least $3h$. The entry floor is attained at row 2 with the old B sign. Since $6\mid h$, a failure requires $3h<e$ strictly. The numerical cutoff calculation remains in milestone 08.

## Checks and scope

The [word and graph check](tie_spectrum.py) read 797,161 first orders through length 12. The unit-child minimum identifies $e$ exactly below $2d$, and unequal child orders identify ties. The test found 76,496 cases below $2d$ through length 11. It constructed 29,524 tie witnesses for input words through length nine, including 118 rises, and verified 10,742 distinct declining continuations directly by integer ghosts.

The existing graph gave 1,969 reachable combinations of vertex and capped incoming scale. All 3,802 two-digit paths with a detected low second order through 243 matched §3. Overflow 244 is only a lower bound. The 29 exact values in range are three times precisely the 29 unit-ending tie depths through 81. The guess “six times an attainable first order” misses 18, 54 and 162 since 3, 9 and 27 are missing from the first orders in this graph. The graph still needs an independent Lean certificate for arbitrary length.

The [row check](five_windows.cpp) traversed 29,524 words through length nine. It tested the comparisons through the smaller of the requested degree and 729. Every tested coefficient passed. At index 0 all 19,682 unit-ending comparisons fit. At indices 1–5 the numbers clipped were 3,728, 11,208, 18,652, 24,648 and 27,508. Endpoint disagreements at indices 0, 1 and 2 confirm that the strict convention matters. These computations do not decide exceptional-step existence.

~~~sh
g++ -O3 -std=c++17 exploration/five_windows.cpp -o /tmp/witt-windows
/tmp/witt-windows
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/witt-tree
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/witt-suffix
/tmp/witt-tree 12 7 > /tmp/witt-tree12.txt
python3 exploration/tie_spectrum.py --tree /tmp/witt-tree12.txt --fast-suffix /tmp/witt-suffix
python3 exploration/growth_checks.py /tmp/witt-tree12.txt
~~~
