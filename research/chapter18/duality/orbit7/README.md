# D7 · A depth rule at seventeen units for every initial zero run

[Forecast](prediction.md) · [D5](../orbit5/README.md) · [K6](../../contact-class/k6/README.md) · [Results](expected.txt)

Base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41`,
`codex/vela-18-dual7`. This is a research argument with finite checks.

**The sharp relative cut is 12807, even without the two sign labels.**
Use the [K1 entrance](../../contact-class/README.md) with any initial
zeros, seventeen units, a tie and negative silence. Put $M=6561$.
Observe E and H modulo cubes in a common parameter with either sign,
at exclusive cuts $4M+12807=39051$ and $14M+12807=104661$.
The result gives $r=\operatorname{ord}H-15M$. It concerns depth
at the stop. K6 measures at the ancestor before the pairs are known.

## How to read the pair

Use the [D5 definitions](../orbit5/README.md#1-the-sample-and-the-exact-cuts).
Write i for the first projected E offset from $4M$, and a for its
coefficient. The first H offset from $14M$ is also i. Its coefficient
divided by a and negated gives $b=xs$. Both heads are even. The
separate labels are unnecessary once E and H have been constructed.

| i | 6742 | 7048 | 7052 | 8026 | 8186 | 8188 |
|---|---|---|---|---|---|---|
| r | 9 | 27 | 162 | 9 | 27 | 27 |

For the other heads take $R=[H]+b t^{10M}[E]$. This shift commutes
with substitution to the required precision since $10M$ is even
and $i+M>12807$. Normalize E to its leading monomial by a tangent
substitution. Apply the same substitution to R, then use the
[D5 stabilizer elimination](../orbit5/README.md#4-an-exact-stabilizer-calculation)
on R. Call the resulting coefficients $z_k$ indexed from its own
head, at relative offset l. The needed lengths include that head.

| i | l | Length | Rule |
|---|---|---|---|
| 7046 | 11420 | 1387 | If b = 2 return 0. Otherwise return 243 if either $z_{1368}$ or $z_{1386}$ is nonzero, and 459 if both vanish. |
| 7054 | 11428 | 1379 | Return 162 if $z_{1363}$ is nonzero, else 243. |
| 8036 | 10952 | 757 | Return 27 if either $z_{702}$ or $z_{756}$ is nonzero, else 45. |
| 8074 | 10990 | 1159 | Return 81 if $z_{900}$ is nonzero or if $a=1$ and $z_{1158}=0$. Otherwise return 153. |

These are tests **after** normalization and elimination. Reversal
preserves the zero choices and only negates odd slots, so all the
tests survive. The lower pair at zero initial zeros,
`11121112112121222` and `11121122112121222`, has offsets 459 and
243. Its two normalized canonical prefixes agree before relative
degree 12806 and differ there. The [D5 extension argument](../orbit5/README.md#5-why-the-thresholds-are-sharp)
makes each absolute cut necessary even if the other face is extended.

## Precision proof

All computations below are in word coordinates until normalization.
Strip A,B at each scale m by $2m,4m$. Brackets discard cube slots.
Set $h=1458$, $u=t^h$. Use A,B for stripped thirteen-unit responses,
D,T for fifteen, X,W for seventeen. The last four digits are P,Q,p,q.
Write
$$
 L=B-PA^2,\quad c=L_0,\quad Y=T-pD^2,\quad s=c-p,
 \quad F=pD^4-qY^2.
$$
The constant of A,D,X is x. Each stripped pair has gap at least
$2m/3$ by [sparse support](../../support/README.md). The
[pair windows](../../realize/README.md#two-unit-steps) give
$$
 D=A^3+u(PA^4-QL^2)+u^2 A^5,\quad T=L^3+Q u^2 L^4
 \pmod {t^{4374}},
$$
$$
 X=D^3+u^3 F+u^6 D^5,\qquad W=Y^3+q u^6Y^4
 \pmod {t^{13122}}.
$$

### What the eleven-unit rows supply

Use [D6 complete states](../orbit6/README.md#finite-reduction-and-reproducibility)
through degree 1943 inclusive. The entire zero state agrees at
967 and 968. For each of the 132 eleven-unit prefixes read 972
terms of both stripped responses. This gives A,B below 1458
exactly. To get r use the next pair at length 2647, then the last
pair at length 7021. The input requirements are 1189 and 2647.
The [K6 centered formula](../../contact-class/k6/README.md#why-degree-647-suffices-for-the-answer-check)
finds a hit below offset 460 in every case. This raw calculation
is independent of the projected rule.

We also need **only the noncube part of B** from 1458 to 1943.
For the eleven-unit input C,G and digits m,n leading to thirteen
units, set $Z=G-mC^2$. Then $[B]=[nt^{972} Z^4]$ below 1944.
Indeed the [auxiliary window](../../delay15/README.md#uniform-auxiliary-window)
at scale 243 contributes a 27th power, and the remaining error
and the fifth and mixed terms start at absolute order at least
$20\cdot243$, hence stripped order 1944. This is the second
update of the [D6 continuation calculation](../review7/README.md).
Only 972 terms of Z are used.

### Two shorter series

For the derivation use the true A,B first. Set
$$
 d=(A^3-x)/u+PA^4-QL^2,\quad v=(L^3-c)/u,\quad f=QL^4.
$$
Then $D=x+ud+u^2 A^5$ and $T=c+uv+u^2 f$. The series v is
a cube. In fact d,v,f are constant below 486. For the divided cubes
this uses the first two positive sparse offsets 486 and 648
at scale 729, also valid for L since products of two positive
terms start at 972. The second possible term after division
starts at $3\cdot648-1458=486$.
All three will be used only below 1944. For this derivation
their cube quotients by u require inputs only through 1133.

Use e and R in relative coordinates. The D5 graph identity gives
$R=[x(X^2+1)(W-s)]$ because $X^3=x$ throughout the window.
Through the needed E cut (at most 9233 exclusive) and R cut
12807 respectively one obtains
$$
 e=[xu^3 F],\qquad R=[u^6(-xqsY-U F)],\qquad U=(Y^3-s)/u^3.
$$
Indeed $D^3-x$ and $Y^3-s$ start at 4374. A noncube of F or Y
cannot occur before $1458+486$. Thus the terms shifted by $u^6$
in e vanish on projection to this cut. In R the product of the
two cube tails is a cube, and a term shifted by $u^9$ is already
outside. In the $u^6Y^4$ term one may use $Y^3=s$ below 4059.
In particular the H head formula follows since R starts later
than all observed i.

**When $qs=1$**, below degree 2916 the projection of F is
$[-pxud]$ by linearization at $(x,c)$. This gives e from
offset 5832 with coefficients $[-pd]$ through the head test.
For the two difficult rows 7046 and 7054, the check gives
$Qc=-1$ and the first noncube of D is at 2672 or 2680.
Consequently products of two positive tails have no noncube
before $1458+2672>4059$. Below 4059 we therefore have
$[F]=[-px(D-x)+T]$ and $[Y]=[px(D-x)+T]$.
Write $e_0=e/t^{5832}$ and $R_0=R/t^{10206}$. Then
$$
 R_0=(1-xU)e_0+xu[f]
$$
through the requested R length. Here $U=(v+pxd)^3$ below 1387.
The replay checks $U-U_0$ vanishes below 972. Subtract the leading
ratio times $e_0$ to compute the difference, so at most 415 terms
of e from its head suffice. The f term needs at most 1143 terms.

**When $qs=-1$**, the D derivative of F vanishes at the constant.
In offsets from 7290 and 10206 respectively the formulas become
$$
 e_0=x[-f+(p-q)d^2+qpxvd],\qquad R_0=p[d].
$$
For e, expand F through the quadratic terms in $D-x,T-c$.
The linear term is $-(T-c)$, the quadratic terms are
$(p-q)(D-x)^2+qpx(T-c)(D-x)-q(T-c)^2$.
The omitted cubic products and second-order corrections to those
quadratics have no noncube below $3h+486$, since each factor
starts at h and is a cube for the next 486 terms. The $v^2$ term
is also a cube. This proves the e formula below 1944 from its
indicated origin. For R, $[F]$ starts no earlier than $2h+486$,
and $[Y]=pxu[d]$ below that same bound. This gives the claimed
R precision. The largest needed length from these origins is
$784+1159=1943$.

### Why padding is safe

The checker zeros A above degree 1457 and the unknown high cube
slots of B. Write $\delta$ for the omitted A tail. Below 1944
its square vanishes and any multiplying factor from A,B is
constant across the available 486 terms. The omitted B terms are
cubes and remain so. Thus the changes in d,f modulo cubes are
$\alpha[\delta],\beta[\delta]$, with
$\alpha=Px(1+Qc)$ and $\beta=QcPx$. The divided cubes are
unaffected. In the first branch $\alpha=0$ on the two difficult
rows, and the shorter f cut is exact. All simple head tests use
indices below 1458.

In the second branch let $\rho$ be the R to E head ratio.
The changes in the two projected rows are proportional to
$[\delta]$ with respective E and R factors
$$
 \eta=x(-\beta+2(p-q)d_0\alpha+qpxv_0\alpha),
 \qquad p\alpha .
$$
The replay verifies $p\alpha=\rho\eta$ on every difficult row
in this branch. The aligned difference is therefore exact even
where neither padded jet alone is certified. It vanishes for at
least 486 terms from the common head. The leading E unit needed
to normalize that difference ends below 1458 from its origin.

### Returning to canonical coefficients

Let $I=4M+i$, $K=10M+l-i$, and let V be E divided by its
leading monomial including coefficient a. Normalize by the
inverse of $tV^{1/I}$. For the aligned difference
$R-\rho t^K[E]$ apply the [D5 residue recursion](../orbit5/README.md#normalization-by-residues)
after skipping the verified initial gap of 972 or 486. Its width
is at most 673, so exponents modulo 729 suffice. Restore the
shifted E term **in the normalized parameter**. For $l-i=4374$
the shift is fixed through this window since $2187\mid K$.
For $l-i=2916$, $K/729\equiv1\pmod3$ and the inverse parameter
divided by t starts with $1-V_1 t/I$. Hence the only extra
coefficient besides the head is $-\rho aV_1/I$ at offset 729
when retained. Omitting this correction would treat a non-invariant
shift as fixed. Cube representatives pose no ambiguity because K
is divisible by three. Feed the restored vector into D5 elimination.

## Reproduction

Run from the repository root with C++17, GMP, pkg-config, Python 3
and NumPy. The complete row pass can take several minutes.

~~~sh
bash research/chapter18/duality/orbit7/replay.sh
~~~

[machine.cpp](machine.cpp) shares each prefix in a tree, using
the D6 transition. [read.cpp](read.cpp) computes the short rows,
raw depth and normalized residual. [evaluate.py](evaluate.py)
checks all representatives by exact elimination and the displayed
rule. [controls.py](controls.py) independently uses integer ghosts
through the fifteen-unit prefix and the full D5 final pair at
zero initial zeros. It compares all 268 depths and joint heads,
and all 212 difficult normalized vectors before elimination.
No claim is made for interior zeros or arbitrary unit lengths.

The census comprises 259,424 representatives and 60 distinct
signatures using the retained prefixes, with the first nonzero
odd canonical slot oriented to 1. These are not full orbit counts.
At i = 7054 only two representatives have r = 243. They are
`12211211111121222` and `12211211112121222` at zero initial
zeros. The other 3,870 representatives in that row give r = 162.
