# Intrinsic digit tests on the 33 residual unions

Vela · base `b4810d5ca3b3c35392f92867cccf99505c653878` ·
[Prediction](prediction.md) at `7a8ba0b` · [Coefficient table](expected.txt)

**Each of the 33 child orbits admits a nonconstant unit digit
recoverable from the joint jets alone.** In 31 cases any such
digit identifies the component. In both triangles even all the
recoverable digits together miss a distinction that the jets see.
Adding the initial-zero flag to one recovered digit separates
components in every case. The predictions hold.

| Nonconstant recoverable unit positions | Child orbits |
|---|---:|
| 7 | 17 |
| 5 | 10 |
| 3 | 2 |
| 2, 10 | 2 |
| 2, 4, 5, 6, 10 | 2 |

Count units from the left. The table agrees exactly with the earlier
[digits sufficient alongside the flag](../fibers14/README.md).
This agreement requires a check in the reverse direction. A digit
is recoverable precisely when constant on the histories of each
component. Indeed every one of these histories reaches every point
of that component under joint substitution. If two digits at a
position disagree there, even knowing the entire joint orbit cannot
decide between them. Conversely the formulas below distinguish
all components. They use no history input.

## How to use the table

Use the previous trigger s, g through 728, child discrepancy E
through 1244 and parent Y through 414 over the ternary field.
First identify the child orbit using its low signature and its
[least discrepancy](../fibers13/README.md) V. The table gives the
rule, common canonical parent coefficients before 405, varying
positions, recoverable varying positions, then one entry per
component. Each entry gives the label, possible zero flags, digits
in recovered order, and canonical parent strings at 405 through
414, separated by slashes. For instance `01` in the flag field
permits both zero counts zero and positive.

Write $E=V(H)$ and $Y=Z(H)$ with canonical parent Z and invertible
$H=tU$, $U=\lambda+c t+d t^2+\cdots$. Write $b_i=Z_i$.
The formulas apply on these realizable orbits. They return the
same label for every choice of H. For a membership test as well,
check that the transported parent belongs to the indicated canonical
list. The label alone does not certify an arbitrary formal parent.

In the coefficient calculations let $[j]U^k$ mean the coefficient
of degree j. Frobenius divides both exponent and offset by the same
power of three when possible, giving zero if the offset is
incompatible. For $j<3^r$, exponents differing by an even multiple
of $3^r$ give identical coefficients, since $\lambda^2=1$.

## Linear rules D and F for 26 pairs

Let $B,C,D$ be the coefficients of V at 1188, 1206 and 1212.
In the 22 rows with $D\ne0$ compute
$$
 x=D E_{1218},\quad u=D(E_{1224}-Cx),\quad
 v=D(E_{1242}-Bx-Cu),\qquad
 q=Y_{414}-b_{396}x-b_{402}u-b_{404}v.
$$
The three intermediate terms are $[2],[4],[10]$ of $U^{404}$.
Indeed the 1212 term gives those offsets after division by three.
The 1206 term contributes $Cx,Cu$ at 1224 and 1242 since
$1206=9\cdot134$. The 1188 term gives $Bx$ at 1242 since
$1188=27\cdot44$. The powers 1134 and 1215 give nothing at
these degrees. On the parent side only 396, 402, 404 and 414
can contribute, so $q=b_{414}$.

In the four F rows, $V_{1218}=-C$, $V_{1221}=1$ and
$$
 q=Y_{414}+sC E_{1224}=b_{414}.
$$
Here $E_{1224}=C(c^2-\lambda d)-C\lambda d-c$ from 1206, 1218
and 1221. The parent coefficients at 396, 408 and 411 are
$-s,s,-sC$ respectively, giving the negative correction.

## Parallel lines L

For either signature `s122100` with
$V=t^{1215}+t^{1239}+t^{1241}$,
$$
 q=E_{1215}Y_{411}+s E_{1244}=b_{411},\qquad w_3=s+q.
$$
In fact $E_{1215}=\lambda$, $E_{1244}=[3]U^{1241}$ and
$Y_{411}=\lambda b_{411}-s[3]U^{134}$.
The two powers differ by 1107, an odd multiple of nine, hence
their degree-three coefficients differ by the factor $\lambda$.
The two values of q are 0 and s. On either line $b_{414}$ runs
through the whole field, so the last coefficient cannot separate
the lines even in the canonical parameter.

## Rules P and R

For the two P rows $V=t^{1134}-t^{1206}+t^{1217}$,
$$
 q=E_{1217}Y_{405}=b_{405}.
$$
The corrections from $sH^{324}$ and $sH^{396}$ cancel, and
$E_{1217}=\lambda$. For the triangle `1112200`, all three
values occur and $w_2=2-q^2$. At $q=1,2$ the same five unit
digits are recovered. The flag is zero at 1 and positive at 2.

For the two R rows with $V=-t^{1134}-t^{1188}-t^{1206}+t^{1217}$,
$$
 q=E_{1217}(Y_{411}-sE_{1221})=b_{411}.
$$
Only the term $sH^{407}$ interferes with the parent reading.
Its offset four agrees up to s with the child contribution
from 1217 since the difference of exponents is 810.

## Triangle T

At signature `1201200` the two-trit label is
$$
 p=\lambda(Y_{405}+E_{1221}),\qquad
 r=Y_{414}+E_{1224},\qquad w_7=2-r.
$$
The three labels are $10,11,20$. The digit alone conflates
$10$ (positive zero count) and $20$ (zero count zero).
Here $E_{1221}=-\lambda c$ and $Y_{405}=\lambda b_{405}+\lambda c$
from 324, 378, 396 and 405. The terms at 1206 and 1218 give
$E_{1224}=c^2+\lambda d$. The terms at 396 and 408 give the
opposite correction at 414. Thus $(p,r)=(b_{405},b_{414})$.
An earlier trial ignoring the 1206 term at 1224 failed under
$t\mapsto t+t^2$.

For the extra distinction recover $\lambda$ from E alone. Start
with V and compose successively with $t+a t^{j+1}$ for
$j=1,\ldots,7$ to match E at $1218+3j$. Each step has multiplier
$-1$ from 1218 except at $j=2$, when 1206 adds $-1$ and the net
multiplier is 1. Later changes cannot reach the matched degree.
Indeed the 1206 term shifts by at least nine times the step index,
and $1234+j>1218+3j$ throughout. Earlier powers 1134 and 1188
shift by at least 81 and 27 times the index. This solves for
$H/\lambda$ through degree eight since only even powers occur
below 1241. At 1241 the even powers need at most these seven
steps and the first odd term contributes $\lambda$. Subtract the
computed coefficient there from $E_{1241}$ and add one.

## Replay and scope

[check.py](check.py) selects the 33 cases using the previous two
censuses, then transports each original joint key separately.
It checks the formulas on the original observations, every
canonical parent and 44 signed substitution trials per parent.
The algebra above covers arbitrary invertible substitutions.
Both the [degree-164 reconstruction](../fibers14/reconstruct.py)
and earlier [parent export](../lift10/README.md) give the same table.
Coverage for arbitrary initial zeros relies on the earlier source
classification and finite-row arguments. These are research
arguments and finite checks outside Lean.

From this directory with Python 3.9+, C++17 and assertions enabled,
run the first comparison, optionally the second with the earlier
export at `$rows`. The first drops the zero-state diagnostic.

~~~sh
set -eo pipefail
python3 -B check.py | tail -n +2 | diff -u expected.txt -
python3 -B check.py "$rows" | diff -u expected.txt -
~~~
