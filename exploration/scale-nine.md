# Why the first 8/7 pair is (63,72)

[08.2 assignment](08-2.md) · [Independent checks](scale_nine.py) · [08.1 status](../lean/STATUS.md#milestone-081-results) · [Original data](../ternary/pairs/witt-pair-classification.md)

**[Verified in 08.2](../lean/STATUS.md#milestone-082-results).** The proof uses the degree-15 certificate for the finite cutoff, independently of insertion and the large minimized graph. Throughout this note the reduced entries $(a,b)$ refer to $(d,e)=k(a,b)$, so the ratio is $b/a$.

## The multiplier theorem

For a [safe word](../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean) in the strict range $2e<3d<3e$, write $e=6m$ using [Safe.six](../lean/WittCarryAtlas/Ternary/SixDivides.lean). If $3\nmid m$, then
$$
 \boxed{18\mid d\quad\text{or}\quad d\equiv 2m\pmod 3.}
$$
In particular if $d=ka$, $e=kb$, and neither a nor b is divisible by three, then $9\mid k$. Indeed $3\mid e$ forces $3\mid k$, so $3\mid d$. If $9\nmid k$ then $3\nmid m$ and the second alternative is impossible. The first implies $9\mid d$, a contradiction.

This multiplier rule is **unconditional through $e=72$** given the argument below. By [safe_or_first and firstExceptional.persistent](../lean/WittCarryAtlas/Ternary/FirstException.lean) and [Rows.exceptional24](../lean/WittCarryAtlas/Ternary/Coverage15.lean), every word with $e<72$ is safe. At $e=72$ the multiplier is already divisible by nine when $3\nmid b$. This endpoint argument makes no claim about safety at equality.

In particular any pair $(7k,8k)$ with $1\le k\le8$ would have $e\le64$ and force $9\mid k$. Equivalently, [Rows.six72](../lean/WittCarryAtlas/Ternary/Coverage15.lean) first leaves only $(21,24)$ and $(42,48)$. Both have $3\mid d$ but $18\nmid d$ and $3\nmid m$. The witnesses below then give a global minimum of 9 for arbitrary word lengths.

**Stronger finite consequence.** In this strict range through $e=72$, the only reduced pair with both entries prime to 3 is $(7,8)$, and its only realization there is $(63,72)$. To see this, write $(d,e)=k(a,b)$ in lowest terms. Then $b\le8$. If b is odd, $6\mid e$ forces $18\mid k$ and $b\le4$, leaving no eligible odd b. The even values of b prime to three are 2, 4 and 8. Only $a=7,b=8$ satisfies the strict inequalities and the prime-to-three condition.

## The double zero explains both witnesses

For a prefix v such that $v0$ is safe, put $D=d(v)$ and $m=d(v0)$. A second zero preserves m and safety. In the range $2m<3D<4m$, either unit c gives
$$
 \boxed{(d,e)(v00cc)=(2m+3D,6m).}
$$
The first sign is the original leading sign of $A(v)$ and the second sign is $-c$. The formula here is for the word ending in **cc**. No terminal zero or insertion is required.

| v | D | m | First degree of $K(v00)$ | First degree of $A(v00cc)$ | Second order |
|---|---:|---:|---:|---:|---:|
| 1022 | 13 | 12 | 39 | $24+39=63$ | 72 |
| 1011 | 12 | 13 | 36 | $26+36=62$ | 78 |

The [04b parents](../lean/WittCarryAtlas/Examples/PairedBranches.lean) and [04c zero children](../lean/WittCarryAtlas/Examples/ZeroContinuations.lean) already supply D, m, signs and $e(v0)=37,36$ respectively. Both children are safe by the strict cutoff above. Thus the two examples share a proof. The reversal of 12 and 13 accounts for the difference of one in the first orders and six in the second orders.

## 1. Two reusable coefficient comparisons

Use $C=\mathrm{auxC}$, $K=B-A^3$, and $a_j=\mathrm{wordGhost}(w,j)$. Write $f\equiv_{<N}g$ for agreement in every degree strictly below N. For normalized rational ghosts use the repository's additive agreement modulo $3\mathbb Z_{(3)}$. Apply Frobenius only after comparison with integral lifts.

**Shift to C.** For safe u and degree i satisfying
$$
 2i<9Q(u),\quad i<9d(u),\quad i<9d(u0),\quad i<3e(u0)
$$
we have $[X^i]C(u0)=[X^i]B(u)^3$. Indeed the zero correction at index 2 starts at $9d(u)$. The [07 index-1 comparison](../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean) compares $a_3(u)$ with $a_1(u)(X^3)$ through i. The latter reads as $B(u)^3$ since the needed degree of $a_1$ is below $3d(u)$. The last two bounds remove the divided powers in $a_2(u0)$. In Lean use `ghost_two_C_of_van`, `ghost_B_below`, `zero_cost_low`, `wordGhost_append` and `expand_cube`. The proof pattern in [rowAgree.aux_cube](../lean/WittCarryAtlas/Ternary/GapCoefficients.lean) is useful here. No division of a field coefficient is needed.

**Repeat a unit.** At $Z$ with $d(Z)=m$, let $x=A(Z)$ and $j=B(Z)$. The exact [A_repeat_sign](../lean/WittCarryAtlas/Ternary/UnitResponse.lean) gives, when $e(Z)>2m$,
$$
 A(Zcc)\equiv_{<6m} C(Z)-x^2 K(Z)-c j^2.
$$
When $e(Z)\ge3m$ the last term drops out by [repeat_window](../lean/WittCarryAtlas/Ternary/GapCoefficients.lean). When $e(Z)<3m$ retain it and compare its degree separately.

## 2. Two zeros, with the preceding depth visible

Let $r=v0$, $Z=r0$, with r safe. From [zeroClass.advance](../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean) and [Safe.high](../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean), $d(Z)=m$, $e(r),e(Z)>2m$, and $Q(r)>4m/3$. Safety passes to Z since r ends in zero. The shift to C gives
$$
 C(Z)\equiv_{<6m} B(r)^3\equiv_{<6m}0.
$$
Using the zero identity $B(Z)=C(r)-A(r)B(r)A(Z)$ and $A(Z)=A(r)+B(r)$ gives
$$
 K(Z)\equiv_{<4m} C(r)-A(r)^3.
$$
Put $F=e(v)$, $M=\min(D,F)$. Always $m\ge M$ and $Q(v)\ge M$ by the scale definitions and the safe zero classes. If $m>M$, then $D=F=M$ by the unequal-order rule and $2m<3D$ by safety. Here v must end in a unit since a safe zero ending has $e>2d$. In the remaining case $m=M$ we also have $2m<3D$.

Apply the shift to C at v. For every $i<4m$ with $i\le3D$ the four comparisons hold. In fact, if $M=m$ then $2i<8m<9M$, and if $M<m$ then $i\le3M$. Thus
$$
 [X^i]K(Z)=[X^i]\big(B(v)^3-(A(v)+B(v))^3\big)=-[X^i]A(v)^3.
$$
This is enough to obtain the first term at $3D$ if $3D<4m$, or vanishing below $4m$ otherwise. In particular $e(Z)\ge\min(3m,3D)$ since $j=x^3+K(Z)$. If $3D<4m$, then $2\min(3m,3D)>2m+3D$ by $2m<3D$. Hence the retained square term cannot interfere. The squared leading sign of x is 1. This proves the claimed first order and sign. If $3D\ge4m$, it gives $d(Zcc)\ge6m$.

In both cases $d(Zc)=2m$ and $d(Zcc)>4m$ force cancellation at the unit-ending tie Zc. By [stateR.at_tie and reset](../lean/WittCarryAtlas/Ternary/RunTransitions.lean) the second order is $6m$ with the sign of $A(Zc)$, namely $-c$.

## 3. One zero after a unit

Let r end in a unit, $Z=r0$ be safe, $d(Z)=m$, $h=e(r)$ and $3h>4m$. This forces $d(r)=m$ by the zero rule. Then $Q(r)=\min(2m,h)>4m/3$ and $P(r)=\min(3m,2h)>8m/3$. Thus
$$
 C(Z)\equiv_{<6m}B(r)^3,\qquad C(r)\equiv_{<4m} A(r)^3.
$$
The first uses the shift to C and the second uses the [07 index-0 comparison](../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean) with `rowAgree.aux_cube`. The zero identity gives $K(Z)\equiv_{<4m}-A(r)B(r)A(Z)$ since $3h>4m$. In particular $e(Z)\ge3m$. Substituting in the repeat window gives
$$
 A(Zcc)\equiv_{<6m} B(r)^3 + A(Z)^3 A(r)B(r).
$$
The degrees of the displayed terms are $3h$ and $4m+h$. For $h<2m$ the first leads, with the sign of $B(r)$. For $h\ge2m$ both vanish below $6m$. In both cases $e(Zcc)=6m$ with sign $-c$ as in section 2. This argument includes $4m<3h\le 9m/2$ outside the earlier open trapped interval.

## 4. Why these two suffixes suffice

Let w be safe, $e(w)=6m$, $4m<d(w)<6m$ and $3\nmid m$. Use [Safe.low_source](../lean/WittCarryAtlas/Ternary/SixDivides.lean) to write $w=Zab$ with b a unit and $Q(Z)=2m$.

1. If $a=0$, `Safe.low_zero_unit` would force $e(Z)=2m<2d(Z)$, contradicting `Safe.six`. Hence a is a unit.
2. The parent $Za$ ends in a unit. By [the unit transition table](../lean/WittCarryAtlas/Ternary/RunTransitions.lean), $2e(w)<3d(w)$ can only result from cancelling at a tie. Hence $d(Za)=2m$ and $e(Za)=4m$.
3. A unit-ending Z could only produce this tie from $2e(Z)=3d(Z)$ with $e(Z)=2m$, again impossible by `Safe.six`. Thus Z is empty or ends in zero. It has $d(Z)=m$ by `Safe.high` and $P(Z)=Q(Za)=4m$ by the unit scale update.
4. If Z is empty, $m=1$ and the only integer in the open interval is 5. The same applies to $Z=0$. Otherwise write $Z=r0$. From $P(Z)=\min(4m,3e(r))$ we get $3e(r)>4m$, where equality is excluded by $3\nmid m$. The first digit a opens a tie with trigger a. For a unit-ending r use [stateR.short_open](../lean/WittCarryAtlas/Ternary/GapOpen.lean). When r ends in zero use `stateC.opening` or `stateO.opening` from `zeroClass.advance`. Equivalently, sections 2 and 3 give $d(Zaa)>4m$, and uniqueness of the cancelling digit gives $b=a$ directly.
5. With r unit-ending, section 3 forces $d(w)=3h$ with $h<2m=2d(r)$. By safety $6\mid h$, hence $18\mid d(w)$. With $Z=v00$, section 2 forces $d(w)=2m+3D$, proving the other residue. This finishes the multiplier argument.

**Shorter verified reduction.** [ScaleSource](../lean/WittCarryAtlas/Ternary/ScaleSource.lean) obtains steps 2–3 directly from the scale update. The unit-ending parent has $P=6m$, so its depth is at least $2m$. A strictly larger depth would force its second order to be $3m$ and its child's first order to be $3m$, contradicting $d(w)>4m$. At depth $2m$ the child must cancel. Now $P(Z)=4m$ and $Q(Z)=2m$ exclude a unit-ending Z directly by the formula for these two scales and `Safe.six`. This part also works for $d(w)\ge6m$.

## 5. Exact description of this range

For $3\nmid m$, the attainable **safe** first orders at $e=6m$ in $(4m,6m)$ are the union of the following three sets.

| Source | First orders |
|---|---|
| Safe pair $(m,h)$ with $4m<3h<6m$ | $3h$ |
| A safe word v of depth m with $e(v)>m$ | $5m$ |
| A rise $D=d(v)<d(v0)=m$ with $v0$ safe | $2m+3D$ |

In the two-zero case $D>m$ would give $e(v)=m<2D$ and hence $6\mid m$, impossible. If $D=m$ equality $e(v)=m$ is excluded in the same way. Conversely append $0cc$ in the first line, $00cc$ in the second and $0cc$ to the already risen word $v0$ in the third. The newly appended zeros are safe since their parents either have unequal orders or end in zero. The base $m=1$ uses the empty v in line two. The three sets are disjoint by residue and by comparison with $5m$. In line three $6\mid D$ by `Safe.six`, giving the stronger residue $d\equiv2m\pmod{18}$ on that branch.

The [constructive converse](../lean/WittCarryAtlas/Ternary/ScaleSpectrum.lean) gives either choice of second sign even when $3\mid m$. Exhaustiveness and disjointness retain $3\nmid m$. [ScaleClassification](../lean/WittCarryAtlas/Examples/ScaleClassification.lean) removes safety for the eligible spectrum through $6m\le72$ because equality would require $m=12$. The separate uniqueness theorem tests the reduced entries by dividing by their actual gcd.

## Reproduction and scope

~~~sh
python3 exploration/scale_nine.py
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/witt-tree
/tmp/witt-tree 12 7 > /tmp/witt-depth12
python3 exploration/scale_nine.py --tree /tmp/witt-depth12
~~~

The [script](scale_nine.py) independently checks all four signed witnesses by integral ghosts, then audits the experimental paired graph. The forward checks give 730 one-zero and 2,224 two-zero comparisons. The predicted spectrum matches all 33 distinct eligible pairs through degree 243, split 11, 17 and 5 across the three lines. Of 113 pairs in the strict range before imposing $3\nmid m$, only $(63,72),(126,144),(189,216)$ have both reduced entries prime to three in the graph. The stored depth-12 integer-ghost tree separately checks 19,864 words in the range through length 11, including 3,144 with $3\nmid m$. These tests use the smaller unit-child order to read $\min(e,2d)$, which equals e in the range tested. Neither finite calculation is a proof of the general statements.
