# RR32 · Which local obstructions come from a child polynomial?

[Plan](plan.md) · [Common quotient](bounds/README.md) · [Independent ranks](review/README.md) · [Direct calculation](verify.py) · [Output](expected.txt) · [Lean](formal/README.md) · [Replay](replay.sh)

**Every minimum has unrealizable local obstruction classes in degrees
1–6 at offset 36 and 1–8 at offset 45, including the control.**
In all other nonnegative degrees the child map is onto. The seven
[RR29 profiles](../rr29/README.md) give six distinct dimension
sequences. At 45 the 64- and 66-parent zero slices give equal
cokernel dimensions despite different [RR31 kernels](../rr31/README.md).

Base `737af688d052bedaedd039b5a7ef1c442bf5616b`. Use the same 56
histories and common substitutions through absolute degrees $6561+c$
and $10935+c$. Keep the grid fixed, slice by $a=-U_c$, and count
distinct minimum subsets within each experiment. The 45 control
resets both final coordinates on the equal-sign chart.

## Map and degree-by-degree answer

On a selected support F in degree d write C for child polynomial
readings, K for child grid-equation readings and L for arbitrary
triples of independently chosen local grid-equation readings, each
on its own slice. Degree means degree at most d on the affine chart.
Since $K\subseteq C\cap L$, the [exact sequence](formal/README.md) is

$$
0\longrightarrow (C\cap L)/K\longrightarrow L/K
\longrightarrow L/(C\cap L)\longrightarrow 0.
$$

The first map is the full child realization map of the RR31 roadmap.
Its cokernel measures which triples cannot come from a single
child polynomial, even allowing adjustment by a joint grid equation.

| Case | Parents at 0, 1, 2 | Minima | d=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Sum |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 36 | 38, 18, 18 | 126 | 2 | 5 | 8 | 7 | 4 | 1 | 0 | 0 | 27 |
| 36 | 32, 21, 21 | 252 | 3 | 6 | 9 | 7 | 4 | 1 | 0 | 0 | 30 |
| 45 | 70, 57, 57 | 324 | 6 | 10 | 15 | 20 | 19 | 12 | 5 | 1 | 88 |
| 45 | 66, 59, 59 | 324 | 6 | 11 | 16 | 20 | 19 | 12 | 5 | 1 | 90 |
| 45 | 64, 60, 60 | 324 | 6 | 11 | 16 | 20 | 19 | 12 | 5 | 1 | 90 |
| 45 control | 74, 54, 54 | 378 | 2 | 7 | 15 | 20 | 19 | 12 | 5 | 1 | 81 |
| 45 control | 68, 57, 57 | 756 | 3 | 8 | 16 | 20 | 19 | 12 | 5 | 1 | 84 |

Every row has zero at degree zero and from degree nine onward.
At degree zero L itself vanishes. At high degrees the child
readings fill all functions on the selected sites.

## A common quotient and its extra terms

Put $B=1+t+t^2$, with $k=2$ at 36 and $k=3$ in both 45 cases.
Restriction to the compulsory opposite-sign half gives a quotient
with series $P=t(2+t)B^k$. The [proof](bounds/README.md) uses
interpolation on one sign and $k+1$ trits. For the whole minimum
add the following polynomial to P, according to the zero-slice size.

| Size | Extra terms |
|---|---|
| 38 or 74 | 0 |
| 32 or 68 | $t+t^2+t^3$ |
| 70 | $4t+3t^2$ |
| 64 or 66 | $4t+4t^2+t^3$ |

**Parent-only variant.** The smaller injection in [RR31 Lean](../rr31/formal/README.md)
uses only parent classes in the three-way intersection H. Its
cokernel series is the table series **plus $tP$**. Indeed RR31
identifies two extra child summands of combined series $tP$.
The [output](expected.txt) gives both versions from degree zero.

## Explicit representatives

Use $x=U_{-2187}, s=V_{-2187}, w=V_0, v=U_{27}$ and let
$\sigma=xw$ on the compulsory half. A basis for the common quotient
lifts to the readings $xa^jM$ with $j=1,2$ and
$1+\deg M\le d<1+\deg M+j$. Here M runs over reduced monomials
in $U_{18},v$ and, at 45, $U_{36}$, with exponents at most two.
On a slice use $V_3+x$ for x and the fixed slice value for a.
This gives a local grid equation. On the half the unique reduced
representative exceeds degree d, proving independence modulo C.

For the remaining classes set $D=w-\sigma x$ and $B_0=s+x$.
Both vanish on the compulsory half and are grid readings on the
residual set, using $V_3+x$ for x and the grid equations $w,s-x$.
The following rule completes the basis on every support.

* At sizes 38 and 74 there is nothing to add. At 32 and 68 add
  $aD,aDv,aDv^2$ in degrees one, two and three respectively.
* At actual 45 add $aD,aB_0,a^2D,a^2B_0$ in degree one.
  In degree two scan $aDv,aDw,aDs,aB_0v,aB_0w$ in order,
  keeping each independent class modulo C and earlier choices.
  Three survive at 70 and four at 64 or 66. In degree three add
  $aDv^2$ at 64 and 66 only.

The [checker](verify.py) verifies local membership and independence.
Reduction on the half separates these additional classes from the
common basis. Their counts exhaust the measured ranks. In particular
the graded cokernel is generated in degree one under multiplication
by the homogenizer and the coordinate readings. A basis term occurring
again one degree later is obtained by multiplication by Z.

## Raising the realization degree

Keeping the original local tuple fixed, allow one more degree in
the child polynomial. The remaining failure has dimension
$\dim(C_{d+1}+L_d)-\dim C_{d+1}$, the rank of multiplication by Z on
the graded cokernel from degree d. Its series is $tB^k$ at 36 and
in the control, and $tB^3+2t$ at actual 45. In particular it is
independent of the choice of minimum within each experiment.
Two extra degrees always suffice by quadratic interpolation in a.

## Checks

Run `bash research/chapter19/rr32/replay.sh` from the root.
The direct computation masks child grid readings onto each slice,
eliminates on the compulsory sites, then tests every selected set
of remaining columns. The [independent audit](review/README.md)
subtracts the RR31 child-kernel ranks from separate minus joint grid
ranks. Both use the RR28 census and field operations. The replay
compares their coefficients and checks all 2,484 supports.
[Astra Lean](formal/README.md) proves the abstract exactness,
cokernel identification and surjectivity criterion. The concrete
polynomial models, representatives and counts are external checks.
