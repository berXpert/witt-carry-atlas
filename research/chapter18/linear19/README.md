# Triangle T · why the last query branches

Vela · base `18cd603a6fc6574e07a67ec3fd57740aa375ed82` ·
[Forecast](prediction.md) at `f12224a` · [Checks](expected.txt)

**The fixed sixth reading $Y_{405}-E_{1221}$ works on both
branches.** This overturns both negative predictions. The earlier
adaptive saving depends on charging one query per individual
coefficient. Allow arbitrary joint linear forms at unit cost and
two fixed readings suffice.

| Query menu | Promised T | T with recognition |
|---|---:|---:|
| Individual coefficients, fixed | 6 | 7 |
| Individual coefficients, adaptive | 6 | 6 |
| Original five fixed, then one fixed linear form | 6 | 6 |
| Any fixed set with at most one linear combination and the rest individual | 3 | 3 |
| Arbitrary linear forms, fixed or adaptive | 2 | 2 |

The first two rows use the [cycle 18 calculation](../queries18/README.md).
A linear form here returns one trit, with coefficients in the
ternary field. It may combine child and parent entries. We count
the selected measurements, without charging for subsequent arithmetic.
All rows assume signature `1201200` known at orders $(486,972)$.
The available coordinates are E through 1244 and Y through 414.
The task is to identify the T component, additionally rejecting
every realizable outsider in the recognition version.

## The sign and the competing labels

The [previous lists](../triangles16/README.md) and
[outsider verification](../queries18/survey.py) give the following
complete input domain after a common invertible substitution H.
They use histories of arbitrary initial zeros followed by eleven
units, under the earlier finite-row and source assumptions.
Write $H=\lambda t W$ with $W(0)=1$, $\lambda=\pm1$. Then
$$
\begin{aligned}
 E&=H^{1134}+H^{1188}+H^{1206}-H^{1218}
       -H^{1234}-H^{1238}-H^{1240}+\tau H^{1241},\\
 Y&=H^{324}+H^{378}-H^{396}+p H^{405}+H^{408}+r H^{414}.
\end{aligned}
$$
For $\tau=1$ the labels $(p,r)$ are 10, 20 and 11 in concatenated
notation. For $\tau=0$ the pairs 11 and 21 both mean reject.
The following identities hold for these formal series independently
of the history classification. Set $x=E_{1221}$ and $y=Y_{405}$.
Then
$$
 r=Y_{414}+E_{1224},\qquad
 L=E_{1241}-E_{1239}+E_{1233}-x=\tau\lambda,\qquad
 M=y+x=p\lambda.
$$
The first and last identities are the [parent corrections](../fibers15/README.md#triangle-t).
The middle one reads the sign directly, zero for an outsider.

The original five readings are $Y_{414},E_{1224},E_{1233},E_{1239}$
and $E_{1241}$. Thus r and $B=L+x$ are known. The two candidate
last readings satisfy
$$
 x=B-\tau\lambda,\qquad y=(p+\tau)\lambda-B.
$$
Every sign in these equations is possible over each admissible
five-reading prefix, by the free coordinates proved below.

* For $r=0$ only 10 and 20 compete. Each allows the same two
  values of x. In 20 the reading y equals $-B$, while in 10 it
  takes both other values.
* For $r=1$ the competition is 11 against rejection. Both allow
  the same two values of y. Only the outsider gives $x=B$.

Over the 81 prefixes on each branch the separating directions
in $(x,y)$ are respectively $y,y-x$ and $x,y-x$, up to nonzero
scaling. Indeed
$$
 D=(y-x)-B=M-L=(p-\tau)\lambda .
$$
In each branch $D=0$ means $p=1$ on T. A nonzero D means 20
when $r=0$ and rejection when $r=1$. Thus $y-x$ replaces the
choice. When membership is promised, $r=1$ already decides 11
and either separating direction from the first branch works.
The trits L, M and D can change sign under reparameterization,
but their indicated zero tests are intrinsic.

## Deriving the sign identity

Abbreviate $[j]W^i$ by $C(i,j)$. Frobenius divides exponents
and compatible offsets by three, with incompatible terms zero.
The relevant even powers contribute
$$
\begin{aligned}
 x&=-C(406,1),\\
 E_{1233}&=C(134,3)-C(406,5),\\
 E_{1239}&=-C(406,7)-C(1234,5)-C(1238,1),\\
 E_{1241}&=\tau\lambda-C(1234,7)-C(1238,3)-C(1240,1).
\end{aligned}
$$
The powers 1234 and 406 agree below offset nine. Since
$1238-134=3\cdot368$, the difference of their degree-three
terms (1238 minus 134) is $-W_1^3=-W_1$. This cancels the
remaining degree-one terms in L.

## Why other coordinates cannot improve the last choice

At fixed $\tau,\lambda,p,r$ the seven entries
$u_j=E_{1218+3j}$ for $j=1,\ldots,7$ run freely. The
[triangular calculation](../fibers15/README.md#triangle-t)
successively adjusts each by composition with $t+a t^{j+1}$,
with multiplier $-1$ except for $+1$ at index 2. The odd
term at 1241 has no effect on these entries. As in
[cycle 18](../queries18/README.md#t--signature-1201200),
indices 8, 9 and 10 freely adjust the final three child trits
at 1242 through 1244 with multipliers $1,-1,-1$ respectively.

All measured coordinates are affine functions of these ten
free trits and $(r,L,M)$. Apart from the displayed formulas,
the only other varying entries satisfy
$$
 E_{1235}=x,\quad E_{1237}=u_3,\quad E_{1238}=u_4-1,
 \quad E_{1240}=u_6-u_2-1,\quad Y_{411}=-x.
$$
The [checker](check.py) verifies these relations exhaustively.
In particular, after fixing the original five and a possible pair
$(x,y)$, the remaining free trits $u_3,u_4,u_6$ and the child
tail are still independent. A proposed last linear form with
nonzero dependence on any of these takes all three values for
every competing label. Removing known terms thus reduces every
successful last form to the two-coordinate test above. For
recognition the sole direction is $y-x$.

## Changing the entire measurement menu

The fixed linear readings $r,D$ suffice. One trit cannot encode
four outcomes. Even with the promise, a single linear reading
would have to be constant on each of the three labels. Its
coefficients on the free trits must vanish, and invariance under
both signs on 10 and 20 then forces its coefficients on L and M
to vanish as well. This leaves r alone, which conflates 10 and 20.

For two fixed linear readings, any dependence on the free trits
would leave at most three disjoint cosets of their image. This
is insufficient for recognition. Under the promise a nonzero
image would require a single separating linear reading in the
quotient, already excluded. Thus every optimal pair ignores all
ten free directions. No individual varying coefficient does so.
This proves the lower bound of three for a fixed menu with at
most one combination. Reading $Y_{414},E_{1224},D$ attains it.

For recognition the plane of optimal fixed forms is unique in
the reduced coordinates. The checker compares the 13 possible
kernel directions in $(r,L,M)$ with all differences across
distinct labels. Only $(0,1,1)$ avoids those differences,
giving precisely the span of r and D.

## Replay

With Python 3.9+ and assertions enabled, from this directory run

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~

This checks the five starting points, both signs, all $3^7$
initial corrections and the triangular tail multipliers. The
21,870 signed inputs give eight reduced rows, each with all
2,187 prefix choices. The checker uses 0 as the reject label.
The coverage argument uses formal substitutions on the stated
windows and earlier word results. These checks are outside Lean.
