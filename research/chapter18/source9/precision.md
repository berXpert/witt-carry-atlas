# Closing the two tied entrances to vertex 917

[Source proof and notation](README.md#the-remaining-entrance-at-96) ·
[Replay](expected.txt) · [Driver](check.py)

The remaining source R has orders $(48,96)$. The graph gives exactly
two types of incoming paths, according to the preceding depth 24 or
32. The two programs evaluate actual rows through 431. This note
justifies **reuse** of a calculation on a different prefix. All
endpoints below are inclusive unless specified otherwise.

## A common reduction

Write $U=A(R), V=B(R)$, $L=\operatorname{auxC}(R)-U^3$.
Here $C=U+V$, $D=U^3+L-UVC$, $Y=D-bC^2$.
The [unit auxiliary bound](../../../lean/WittCarryAtlas/Ternary/CrossingWindow.lean)
gives order at least 216 for L. In the expression for $A(R0bb)$,
expand $-bY^2$ and cancel $bC^4$. The remaining terms are

$$
 V^3+C^2(V^3-L+UVC)-C^7-bC^8+bC^2D^2-C^4D-bD^2.
$$

Indeed $C^5-C^2D=C^2(V^3-L+UVC)$. Every monomial in U,V,L now
has weight at least 288 for respective weights 48,96,216. This
also holds for $B(R0bb)=Y^3+bY^4$ through the tested window.
For a cutoff $r\ge288$ it suffices to retain

| Input | Last required degree |
|---|---:|
| U | $r-240$ |
| V | $r-192$ |
| L | $r-96$ |

For L this uses the sharper fact that every occurrence has other
factors of total weight at least 96. Take r equal to 288 unless
the first order is 288, in which case include the first nonzero
term after the zero. Taking a maximum over branches is harmless.

## Transferring the auxiliary error

Use the [ghost comparison](../../chapter16/transfer/README.md#notation-and-precision)
and [entrance calculation](../entrance/README.md#3-precision-of-the-two-ghost-corrections).
Write $L_j=G_{j+2}-\phi G_j$ for substitution $\phi:t\mapsto t^3$.
Appending digit a shifts $L_j$ to $L_{j+1}$ of the parent minus
$\Delta_j(a,X)$, where X is the parent's first response and
$\Delta_j=D_{j+2}(a,X)-D_j(a,X^3)$. All congruences here are up to
coefficients in $3\mathbb Z_{(3)}$. Below 288, $L_0(R)$ reduces
to L since $3\operatorname{ord}V=288$ and $9\operatorname{ord}U=432$.

In a cost whose first relevant power is h, precision n needs X
through $n-(h-1)\operatorname{ord}X$. This holds even for rational
coefficients by ordinary degree counting. Use identical lifts
through that point. A change of lifts by a multiple of three
changes each divided power $(a+X)^{3^j}/3^j$ by a multiple of
three, by the binomial theorem. Thus the comparisons also work
after any common integral lift of the aligning substitution.
Only the sum of the rational costs is reduced modulo three.
The unit thresholds for indices 0,1,2 are 9,21,27 respectively.
The corresponding zero thresholds at indices 1 and 3 are 9 and 81.

## Preceding depth 24

[early.cpp](early.cpp) uses $R=P0a$, $Z=P0$. Both P and Z have
depth 24, with $e(Z)\ge72$. The graph checks $e(P)=36$ or
$e(P)\ge48$. For zero-ending P both orders one step earlier are
at least 24. Thus its first scale is at least 72 and its second
scale is at least 48 except at $e(P)=36$, where it is 36.
Safety follows from the safe prefix R. The calculation checks
$r\le375$, strengthened to $r\le300$ when $e(P)=36$.

Put $n=r-96\le279$. By the [five row bounds](../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean),
$L_2(P)$ vanishes below 324. Consequently

$$
 L\equiv-\Delta_1(0,A(P))-\Delta_0(a,A(Z))
 \quad\text{through }n.
$$

Both costs need degree $r-288$ of their input. To compute U by the
unit formula retain $B(Z)$ through $r-240$ and $A(Z)$ through
$r-264$. For V the auxiliary term of Z equals $B(P)^3$ through
$r-192$ by [Safe.shift_aux](../../../lean/WittCarryAtlas/Ternary/GapScale.lean).
Indeed $r-192\le183<216$, and in the lower-scale case it is at
most 108, below 162. The remaining unit terms start with the fourth
power of $A(Z)$, or involve $B(Z)$ with at least four first-depth
units of other weight. Thus the same Z precision suffices. Pull
the Z request back across the zero and additionally keep $A(P)$
through $r-288$ and $B(P)$ through $\lfloor(r-192)/3\rfloor$.

## Preceding depth 32

[ladder.cpp](ladder.cpp) uses $Y_0=W0$, $P=Y_0c$, $Z=Pi$, $R=Za$.
The successive pairs at $Y_0,P,Z,R$ are
$(8,\ge24),(16,32),(32,48),(48,96)$. The graph forces these
histories and gives $d(W)=8,e(W)\ge12$. If W ends in zero its
predecessor has second order at least eight. Thus the first scale
of W is at least 24 and $L_4(W)$ vanishes below 324.

Now $r\le312$ and $n=r-96\le216$. The first zero cost starts
no earlier than $81\cdot8$, and the last two unit costs no earlier
than $21\cdot16$ and $9\cdot32$. This leaves only

$$
 L\equiv-\Delta_2(c,A(Y_0))\quad\text{through }n.
$$

This needs $A(Y_0)$ through $n-26\cdot8$, at most eight.
The ordinary precision rule pulls back U and V through the three
units and zero. At P the nondeclining branch is excluded by testing
its successor through 32. That comparison uses $A(P)$ through 16
and $B(P)$ through 32.

## Outcome

The two tied runs have maximum rises 375 and 312. For $e(R)>96$
the [high branch](vertex.cpp) gives only 288 on equal paths.
These calculations exclude the first exceptional step at 96 and
also exclude the previously open rise to 378 via vertex 917.
They leave the other scale-twelve histories in the
[minimum study](../twelve/README.md) separate.
