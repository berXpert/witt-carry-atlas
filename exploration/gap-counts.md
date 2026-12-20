# Two zeros and the exceptional step

[06.3 handoff](06-3.md) · [Direct check](gap_counts.py) · [Zero-gap manuscript](../ternary/transitions/zero-gaps.md) · [Exceptional step in 07](../ternary/divisibility/witt-divisibility.md#result)

**[Verified in Lean](../lean/STATUS.md#milestone-063-results).** The proofs include both exceptional cases as implications. No exclusion is assumed. The [general defect identity](../lean/WittCarryAtlas/Ternary/FirstDefect.lean) also applies to arbitrary prefixes.

## A test using only first orders

Let $w$ end in a unit (1 or 2). Write $d=d(w)$, $e=e(w)$, $t=d(w0)$, $v=w00$, $x=d(v)$. Set
$$
 L_1=d(w0011),\quad L_2=d(w0022),\quad m=\min(L_1,L_2).
$$
The [exceptional step](../ternary/divisibility/witt-divisibility.md) means $d=e$ and $2t\ge3d$. The equality $d=e$ is automatic if $t>d$ by the zero-branch rule.

| Case | At the end of the two zeros | Repeated-digit test | Number of cancelling endings among 11, 12, 21, 22 |
|---|---|---|---:|
| $2t<3d$ | $e(v)>2x$ | Both $L_b>4t$ | 2 |
| $2t=3d$ | $e(v)=2x$ | One $L_b=4t$, the other $>4t$ | 1 |
| $2t>3d$ | $e(v)<2x$ | Both $L_b=6d<4t$ | 0 |

Consequently, each of the following detects exactly the exceptional steps.
$$
 \boxed{2t\ge3d\iff e(w00)\le2d(w00)\iff m\le4t.}
$$
Equality and strict inequality also correspond in all three tests. In particular, no exceptional step anywhere is equivalent to the universal assertion that after two zeros following a unit, **both** choices of opening unit are cancelled by repeating them.

### Proof from the carry states

1. If $2e\ge3d$, the first zero gives C at depth $d$. The next zero preserves C and the depth. If $2e<3d$, the first zero gives E with $h=e$. When $t\le h$ the second zero gives C with depth $t$. In both C cases $x=t\le d$. The odd rows are above $8x/3$, hence $e(v)>2x$. A unit $b$ makes the pair $(2x,4x)$ with trigger $b$. Indeed the shifted positive even rows lie strictly above $4x$ while the odd scalar cost has sign $-b$ there and is subtracted.
2. The remaining E case has $t>h$. The unequal-order zero rule forces $h=d=e$. The odd rows in E are above $2h$, and $2h<3t$ permits comparison with genuine B there. Thus $e(w0)>2h$. If $t\le2h$, the second zero preserves $t$. If $t>2h$, then $x>2h$. In particular $2x$ and $2t$ lie on the same side of $3h$, including equality. Now $v$ has state O and $e(v)=3h$, since $h<x$.
3. In O with $2x<3h$ the corrections dominate, again giving $(2x,4x)$ with trigger $b$, and $x=t$. In O with $2x>3h$ either unit gives depth $3h$ and second order strictly above $6h$. Every second unit therefore gives $6h$.
4. In O at equality $2x=3h$ we have $x=t$. Exactly one opening unit cancels. Both children have second order $4x$ by [06.2b](../lean/WittCarryAtlas/Ternary/NoConsecutive.lean). The cancelling child has depth $>2x$, so the next unit copies $4x$. The declining child has depth $2x$ and is tied. Its trigger is the opening digit $b$, because the shifted positive even rows lie strictly above $6h=4x$ and the subtracted odd cost has sign $-b$. Only its repeated continuation cancels.

For this argument one needs the leading sign at the O boundary, even when the order is already known. The stronger trapped-row comparisons of 06.3 and the pre-exception induction of 07 are unnecessary.

## A counting recurrence for every starting prefix

For an arbitrary ternary prefix $v$, let $J_n(v)$ count the $2^n$ length-$n$ **unit-only** continuations that cancel on the last digit. Zeros are allowed anywhere in $v$. For $s\ge0$ let
$$
 T_s=\frac{2\cdot4^s+(-2)^s}{3},\qquad
 H_s=\frac{2\cdot4^s-2(-2)^s}{3}.
$$
These are the two [06.2d counts](../lean/WittCarryAtlas/Ternary/TieCounts.lean) for length $2s+1$ from an R start at or above a tie, respectively.

For $a=1,2$ let $t_a,h_a$ count length-$a$ unit continuations of $v$ reaching a tie and a ratio strictly above two, respectively. Then
$$
 \boxed{J_{2s+1+a}(v)=t_a T_s+h_a H_s.}
$$
To see this, split off the first $a$ units. Their endpoints are R by 06.1. An R endpoint below two cannot contribute an odd-length final cancellation. A trapped endpoint stays trapped. A ratio at or below $3/2$ moves to a tie or above two in one unit, without cancelling, and has zero cancellations on the last digit of a positive even-length remainder. The other two starting categories give the displayed terms.

Both sequences solve the recurrence with characteristic polynomial $(z-4)(z+2)$. Thus for every prefix, even when it ends in zeros,
$$
 \boxed{J_{n+4}=2J_{n+2}+8J_n\qquad(n\ge2).}
$$
The four observations $J_2,J_3,J_4,J_5$ determine the whole sequence from length two onward. For example, $t_1=J_2$ and $4h_1=J_4-2J_2$.

### Why the first step is special

For $w$ ending in a unit define
$$
 D=J_5(w0)-2J_3(w0)-8J_1(w0).
$$
The verified sharp rule is
$$
 D=\begin{cases}
 0 & d(w0)\le d(w),\\
 16-8J_1(w0) & d(w0)>d(w).
 \end{cases}
$$
In the absence of a rise, $w0$ is C or E with $t\le h$. It is untied and either child has ratio at least $3/2$. Starting at exactly $3/2$ gives $(J_2,J_4)=(2,4)$, since either unit enters a tie. Every other ratio above $3/2$ gives $(0,0)$ by trapping or the even-length rule. This gives $D=0$.

After a rise, $w0$ is E with $t>h=d=e$. Both children have ratio below $3/2$. From either such child the next unit reaches a ratio above two, giving $(J_2,J_4)=(0,8)$ by $H_0=0,H_1=4$. Hence $J_3(w0)=0$ and $J_5(w0)=16$. A hypothetical E tie subtracts 8. In particular the sign of $D$ detects a rise, even a rise smaller than the exceptional threshold.

The old exchange gives a sharp example. For 1011 the zero raises the order from 12 to 13. The resulting prefix 10110 has $(J_1,J_3,J_5)=(0,0,16)$. This disproves extending the universal recurrence to $n=1$.

## Reading the exceptional step from counts

Apply the table to $v=w00$. The two opening units reach two ties in the ordinary case, one tie and one ratio below two at the boundary, or two ratios above two in the strict case. Hence

| Step | $J_2$ | $J_4$ | $J_{2s+2}$ | Limiting fraction on even lengths |
|---|---:|---:|---:|---:|
| Ordinary | 2 | 4 | $2T_s$ | $1/3$ |
| Boundary | 1 | 2 | $T_s$ | $1/6$ |
| Strict | 0 | 8 | $2H_s$ | $1/3$ |

The strict and ordinary cases have the same limit but different finite counts. For a set of $N$ unit-ending stems, let $A$ and $B$ sum $J_2(w00)$ and $J_4(w00)$ over the set. Its strict count $S$ and boundary count $Q$ satisfy $8S=B-2A$ and $Q=2N-2S-A$. These are counts over a specified continuation experiment. They do not give a global rate over arbitrary ternary endings.

## Reproduction

The [script](gap_counts.py) uses all 797,161 words through length 12. It checks each recurrence instance fitting that length, plus both gap probes for the same stems. A second computation reads both difference coordinates directly through degree $2x$ at every tested $w00$.

* All 1,636 recurrence tests with $n\ge2$ passed. Of the 3,280 tests at $n=1$, 14 failed. All 14 were explained by the one-zero rise rule. Among 728 unit-ending stems through length six, the defect was 16 in 14 cases and zero in 714.
* There were 6,560 unit-ending stems through length eight, including leading zeros. A single zero gave 0, 1, 2 cancelling endings in 910, 112, 5,538 cases respectively. Two zeros gave 2 in all 6,560 cases. All 7,376 even-length suffix checks passed. There were 118 first-zero rises. None reached the exceptional threshold, so the two exceptional rows have **no genuine witness** in this test.
* The [existing gap scan](../ternary/transitions/results.txt) concerns a different population. It independently tests 29,040 repeated-digit continuations from trapped stems with sufficient precision.

~~~sh
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/witt-tree
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/witt-suffix
/tmp/witt-tree 12 7 > /tmp/witt-tree12.txt
python3 exploration/gap_counts.py /tmp/witt-tree12.txt --fast-suffix /tmp/witt-suffix
~~~
