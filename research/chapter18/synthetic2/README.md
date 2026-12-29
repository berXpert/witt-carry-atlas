# Synthetic Cohomology of Witt Carries II

## Arithmetic realizability and parameter geometry

[Manuscripts I–V](../papers/README.md) · [Series I–V](../synthesis/series.md) · [Comparison across domains](../synthesis/README.md#5-what-carries-across-domains)

Draft · Chapter 18 · Cycles 26–47 · opening base `845d5a44c4693904056ab528fea970b91a3f38d5`

**Abstract.** [Paper I](../synthetic/README.md) answers a linear question. When can a
partial observation lift through the carry equation? Here we ask when
two such lifts can come from the same arithmetic history. We first
compare the linear transport with appending two digits. We then separate
the freedom of a parameter from the choice of a word. Both sources of
freedom occur even when the two transports agree exactly.

Two later results distinguish existence from recovery. The
[positive insertion construction](../mid46/README.md) realizes
a prescribed width m and four arithmetic readings at every large
enough exact length, with a polylogarithmic overhead above m.
[Sections 44–51](#44-the-graph-of-a-reading) study surviving
diagonal histories. They describe the low endpoints compatible
with a ratio and recover that ratio from one chosen input.
The length bound for unrestricted realization does not establish
the same threshold under fixed diagonal deficit and signed state.

### 1. The realization problem

Work over the ternary field. Take any number of initial zeros and
eleven units giving a tie, with first two responses A,B of orders
486,972. Write s for the leading coefficient of B, $g=s(A+B)$,
$u=g_{486}$ and $E=sB-A^2$. Let Y be the first response before
the last digit. At width $1\le w\le81$ put $q=\lceil w/3\rceil$.
Fix s and the following observations, including both endpoints.

| Scale | g through | E through | Y through | Free parent slots |
|---|---:|---:|---:|---|
| 243 | 728 | $1214+w$ | 404 | 405 to $404+q$ |
| 729 after appending $(-s,-s)$ | 2186 | $3644+w$ | 1214 | 1215 to $1214+q$ |

Keep cube terms in E. This is the $r=0$ window of Paper I. Over a
consistent source observation the formal lifts form a torsor for
$V=\mathbf F_3[t]/t^q$, by adding $t^{405}D$ to Y for $D\in V$.
For arithmetic lifts take the union over words of their joint jets,
then intersect with the observation. For the saturated version first
allow a common invertible substitution on all series of each word.
Restricting its linear term to one gives the tangent version.

The order of these operations matters. At width 30 the [eight largest
raw fibers](../fibers12/README.md) each have 8 raw and 729 saturated
parents against 59049 formal lifts. Even a saturated set can fail to
be affine. Over $s=1,g=t^{486},E=t^{1217}$ the [two parents](../fibers13/README.md)
are $t^{324}+c t^{405}-t^{407}$ modulo $t^{415}$ for $c=0,-1$.
A nonempty affine space over this field has cardinality a power of three.

### 2. The difference between transports

**Proposition.** For a pair of matching parameterized histories with
parent difference D in offset coordinates, actual minus formal
transport is the natural linear endomorphism
$$
 R_u(D)=uD-D^3.
$$
For $u=-1$ it is invertible. For $u=1$ its kernel is the constant
line and its image is $tV$. In the latter case there is an exact sequence
$$
 0\to\mathbf F_3\to V\xrightarrow{R_1}V
 \xrightarrow{[t^0]}\mathbf F_3\to0 .
$$

Indeed the [linked response identities](../lifts24/README.md)
give matching target observations and $Y'=-sE-Y^3$ modulo
$t^{1242}$. The measured E suffices since $w\ge q$. Subtracting
gives $-D^3$ after removing $t^{1215}$. The [formal map](../lifts21/README.md)
gives $-uD$. For a prescribed residual the constant equation has
multiplier $u-1$. At positive i the equation has multiplier u on
$D_i$ and subtracts only $D_{i/3}$ when three divides i. This solves
all higher equations successively.

For a substitution f with linear term $\epsilon$, both offset
actions are $D\mapsto\epsilon D(f)$ because 405 and 1215 are odd
multiples of 81 and $q\le27$. Cubing commutes with this action.
All maps also commute with decreasing q. The end terms carry the sign
action. This proves naturality on differences. A zero residual tests
agreement of transports on an existing pair. It supplies no word.

### 3. When does agreement require two histories?

Suppose $u=1$. Project the parent fiber by forgetting 405 alone.
A nonzero agreement is exactly a pair of distinct points over one
projected point. Fix such a projected point and a history realizing
it in some parameter. Let H stabilize the observation and K also
stabilize the projected parent. The low g and early Y are fixed
by the [support bounds](../lifts24/README.md). The omitted line is
invariant by the calculation above.

**Orbit criterion.** The attainable values of $z=Y_{405}$ from that
history over the fixed projection form one K-orbit. A single history
suffices precisely when some such orbit has more than one element.
If every orbit is a singleton, distinct histories are necessary and
sufficient provided their singleton values differ.

To prove this, divide any second change of parameter by the first.
The relative change fixes the observation and the projection, hence
belongs to K. Conversely every member of K gives another representative.
On the affine line the action has slope $\epsilon$ and translation
given by the displacement of the zero representative. Thus the orbit
has size 1, 2 or 3. In the tangent case a nontrivial translation
already generates the whole line. The proof works separately over
each projection, even when the union of parents is non-affine.

### 4. Evidence and the next question

At width 81 the [full substitution census](../lifts24/README.md)
has 93 child classes with variation at 405, 49 with a pure difference
and 24 with nonzero agreement. Of the 24, [19 admit one history](../lifts25/README.md)
and five require distinct histories. For instance the words
`21122112211` and `021122112211` give tails beginning 202 and 002
with all remaining slots zero in the listed parameters. The necessity
claim uses the exhaustive stabilizer calculation. Exhibiting two words
alone proves only existence.

How early can the loss of a K-orbit be predicted? For
`12121211111` and `12121211211` the H action permits variation
through width 80 in both cases, while K permits it through 80 and
72 respectively. This motivates solving the two substitution equations
with shared coefficients. A general description of the projected
points attained by words remains open.

Run `python3 -B check.py` here for the linear calculation and the
24 displayed witness differences. The arithmetic counts use the linked
research replays. This draft gives no global realization theorem or
Lean verification of those counts.

### 5. A predictor before the first conflict

For a step $t+c t^{h+1}$ a monomial of positive degree i first
contributes a possible change at $i+h k_i$, where $k_i$ is the
largest power of three dividing i. At the minimum, sum the original
coefficients weighted by $i/k_i$ and multiply by c.
[Lift26](../formal26/README.md) proves this rule, including
cancellation. Two required changes must use the same c, so when
both weights are units the two quotients must agree. Subsequent
coefficients still need testing.

In the [cycle 26 calculation](../lifts26/README.md) the pivots
are $1212+3h$ and $404+h$ for steps 2 through 27 under the given
support conditions. At step 25 the shorter-lived example in §4
requires 0 from E at 1287 and 2 from Y at 429 on its best branch.
These slots enter together at width 73. Its partner survives until
E fails at 1295. Yet their parents already differ at 426.
Across both relevant child orbits, a parent prefix through 426
at a common representative determines the cutoff, and 425 fails.
This last statement rests on enumeration of incoming jets.
The first-change law alone gives no such prediction.

The [full width-81 classification](../lifts27/README.md) now
covers 1,357 joint orbits over 1,045 child orbits. With the full
child given, degree 426 suffices across all of them. Outside the
synchronized hypotheses the sharp endpoint is 423. These are
prefix lengths for predicting the last width of purity. The next
question asks how many linear measurements distinguish actual points.

### 6. One reading in a chosen parameter, two uniformly

Cycle 27 · base `536c036e222338e3afb6a20a9cffad9ac38b3f85` · [Forecast](separation.md)

Fix width 81 and one of the five child classes of §4 that require
distinct histories. Choose the least E in increasing coefficient
order. The [classification](../lifts27/README.md) gives 2, 2, 3, 3, 3
parent points in the five fibers. Forgetting 405 gives respectively
1, 1, 2, 2, 2 projected points. Each full point is fixed by the
child stabilizer. Thus changing the transport to this E cannot
change the point assigned to a history. Multiple raw joint jets
can give the same point. The object to recover here is that point
within a known fiber.

**Theorem.** At the chosen representatives, one scalar linear
measurement suffices simultaneously in the five fibers. If the
same linear measurements must separate the points after every
common invertible substitution, the minimum is two. The lower
bound already holds for tangent substitutions. The only pairs
of individual coefficients that work uniformly are
$(405,414)$ and $(405,426)$.

Here uniform separation means that the readings are injective
within each transformed fiber. Their numerical values may change.
The linear forms are fixed over the ternary field, with no choice
depending on the child or the change of parameter.

**Finite input.** Write $e_i=t^i$ modulo $t^{432}$. Translate each
fiber by one of its own points. The [listed tails](../lifts27/expected.txt)
then give the following sets, with the last two rows using a
base point selected from the pure pair.

| Signature | Translated points |
|---|---|
| 1100000 and 1102200 | $0,-e_{405}$ |
| 1112200 | $0,e_{405}+e_{411},-e_{405}+e_{411}$ |
| 2120000, zero at E degree 1292 | $0,e_{405},v$ |
| 2120000, one at E degree 1292 | $0,-e_{405},-v$ |

Here $v=e_{414}-e_{426}+e_{429}$. Hence $Y_{405}-Y_{414}$
separates in the displayed coordinates. Translation adds a common
scalar to all readings in one fiber.

**Lower bound.** Suppose one linear form L works in all parameters.
Normalize $L(e_{405})=1$ using the pure pair. For any tangent
substitution f signature 1112200 requires
$$
 0,\quad 1+L(f^{411}),\quad -1+L(f^{411})
$$
to be distinct. Thus $L(f^{411})=0$ for every such f. Taking the
identity kills $e_{411}$. Taking $f=t+t^{1+h}$ for h from 1 through
6, the differences $f^{411}-e_{411}$ have first terms
$137e_{411+3h}$ and are supported on multiples of three. Their
triangular coefficient matrix spans all six slots from 414 to 429
in steps of three. Therefore $L(v)=0$, contradicting separation in
the first 2120000 row. This argument applies to any collection
of fibers containing the two indicated configurations.

**Upper bound.** A difference at 405 stays visible there. The only
remaining comparisons have difference $\pm v$. Under substitution
the 414 and 426 coefficients of v stay 1 and −1. Indeed 414 is
divisible by nine, so its later terms miss 426. Both leading powers
are even. Reading 405 together with either coefficient suffices.
The identity forces 405 and one of 414,426,429. The step $t+t^2$
cancels 429 since $426/3=142$ is one in the field. This excludes
the last candidate.

Run `python3 -B separate.py` here to check the finite differences
and triangular pivots. The lower bound is for common fixed linear
forms. A measurement chosen after normalizing the child has the
one-reading cost above.

### 7. Formal residual

[Lift27](../formal27/README.md) proves the algebra of §2 for every
positive truncation, including the exact sequence, inversion for
the negative sign and compatibility with truncation and signed
substitution. The shift calculation holds through width 81 in
offset coordinates. The arithmetic application here uses at most
27 slots. [Lift28](../formal28/README.md) proves the six pivots,
the span argument and the scalar lower bound of §6 conditional on
the displayed configurations. The realization counts, orbit
computations and upper bound remain research arguments.

### 8. How much does knowing the child save?

Cycle 28 · base `86edb940fb5e74229dd3ed779cfa0a913e4c0494` · [Forecast](costs.md)

Extend §6 to **all 24** agreement classes at width 81 and r = 0.
Within each known child recover the orbit of the parent under the
child stabilizer. Different orbits must have disjoint sets of readings.
Outputs may vary within an orbit. A fixed instrument here is a list
of ternary linear forms on slots 405 through 431. We count its scalar
outputs. In the last column one bit of the already measured child
selects one of two lists. We do not charge a parent reading for it.

| Parameter convention | One fixed list | Choice using one child bit |
|---|---:|---:|
| Least E representatives of §6 | 2 | 1 |
| Every common invertible substitution | 3 | 2 |

These costs are exact. They concern separation within a known
fiber. The decoding rule may use that fiber and its parameter.
The bit controls only the choice of linear forms.

**Arithmetic input.** The [orbit calculation](../lifts28/README.md)
leaves the five fibers of §6 and 17 fibers with just one orbit.
The other two, of signatures `1110000` and `2110000`, are indexed
by their first sign s. Set
$$
 A=e_{405},\qquad P=e_{414}+e_{426},\qquad Q=e_{423}+e_{429}.
$$
After a translation the two orbits in each of these fibers are
$$
 U=\{aA+bP\},\qquad V_s=\{a(A-sQ)+bP\},
 \quad a=\pm1,\quad b\in\mathbf F_3.
$$
If linear readings must also be **constant** on each orbit, no
number suffices. Constancy on U kills A and P. Constancy on
$V_s$ then kills Q, collapsing the two images.

**Chosen representatives.** Use one bit indicating membership in
the two displayed child classes. There read 423, which distinguishes
zero from the two nonzero values after translation. Elsewhere use
$Y_{405}-Y_{414}$ by §6. Without this bit a pair of individual
coefficients, 405 and 429, works. On the five fibers the only
comparisons missed at 405 have a nonzero difference at 429.

Suppose one fixed linear form L suffices. The pure pair forces
$L(A)\ne0$. If $L(P)\ne0$, varying b sweeps the field on each
orbit. Consequently $L(P)=0$. The two nonzero values from U leave
only zero for $V_s$, so $L(A)=sL(Q)$ for both signs, impossible.

**Every parameter.** A tangent change $t+c t^2+\cdots$ sends P
to $P+cQ$ and fixes A and Q. A sign fixes P and acts by sign on
A,Q. This follows by cubing at the three-parts of the exponents.
Thus the bit selects 414,423 for the displayed fibers and 405,414
elsewhere. On the former, differences across orbits with nonzero
P coefficient survive at 414. The others survive at 423. Even
with a child-specific choice, one reading fails on a single
displayed fiber. Indeed, taking the same a in both orbits gives
all nonzero vectors of the plane spanned by P,Q after varying
b, a and c. Any scalar linear map kills some such vector.

Without the bit a linear map into two trits would therefore have
to be bijective on this plane. For signature `1112200`, the
differences include $e_{411}\pm A$. Under tangent substitution,
$f^{411}$ sweeps
$$
 e_{411}+\langle e_{414},e_{417},e_{420},e_{423},e_{426},e_{429}\rangle .
$$
Indeed step h from 1 to 6 changes the next slot $411+3h$
by 137 times its free coefficient, preserving earlier choices.
This strengthens the span calculation of §6 to actual attainment.
The plane lies inside the translating space. Hence some change
maps $f^{411}$ to the same two readings as A, causing a collision.
These two fibers alone force the third reading.

**Optimal coefficient lists.** In the uniform problem any list
must detect the pure A difference and every nonzero vector of
the P,Q plane. At minimum size this forces 405, one of 414,426
and one of 423,429. Every such triple works by the bit argument
and §6, since P and Q each have two equal entries. The earliest
possible last slot is **423**, even allowing arbitrary linear
forms on the prefix, because the difference Q is invisible earlier.
For the least representatives 405 and 429 form the unique optimal
coordinate pair. A pure A forces 405 and the other slot must see
both Q and the vector v of §6. Their supports intersect only at 429.

Run `python3 -B costs.py` here to replay the coordinate search on
the enumerated orbit differences. Tangent steps after six cannot
change these differences in the stated window. The classification
and the cost comparison remain research results.

### 9. Measuring an orbit by one value

Cycle 29 · base `e3e891459c6ff0aee17ff70e0726c35a382574c0` · [Precision forecast](prefix-forecast.md)

Section 8 allowed the output to vary within an orbit. Now require
one value per orbit. Keep either mixed signature and the same
width-81 orbits even when we reveal fewer coefficients to the
reader. We seek to recognize these full orbits from partial data.
Recomputing stabilizers at lower width would change the problem.

**Theorem.** Given the signature and low g, allow an initial segment
of E to select a polynomial in the parent slots. For both mixed
classes, the sharp inclusive endpoints are **1269 for E and 423
for Y**. At these endpoints degree two in the parent is necessary
and sufficient. Neither endpoint can be reduced even with arbitrary
functions and all the other slots of the original window.

**The origin matters.** In the notation of §8 the actual parent
sets are $Z+U$ and $Z+V_s$, where the [arithmetic calculation](../lifts29/README.md)
gives
$$
 Z=s(e_{324}-e_{402}-e_{406}-e_{408}-e_{422}-e_{424}-e_{426}).
$$
At the chosen representative, $Y_{423}^2$ reads zero on the
first orbit and one on the second. A linear part constant on both
kills A, P and Q, so no affine form separates. Moreover the two
orbits contain points differing by Q alone up to sign, proving
the parent lower bound.

**Sufficiency of the child prefix.** Through 1269 the canonical E is
$$
 E_0=e_{1134}-e_{1206}-e_{1218}+e_{1224}.
$$
Here $e_i$ denotes the monomial in the relevant window. Normalize
the measured E back to this prefix, acting on the parent at the
same time. Only steps $t+c_h t^{h+1}$ through h = 17 are needed.
A sign fixes the canonical E and preserves the two parent sets.
At step 1 the contributions at 1215 cancel and the slope at
1221 is 2. At step 2 the contributions from 1206 and 1218 at
1224 cancel. Choose this step freely. For $3\le h\le17$ the
unique first change has degree $1218+3h$ and slope 2. Indeed
$1206+9h$ and $1134+81h$ are later, and the leading coefficient
at 1218 survives the preceding steps. All visible E degrees in
this range are multiples of three. The successive pivots determine
a normalization for each of the three choices at step 2.

For completeness, if two normalizations agree on the child
prefix, their relative substitution stabilizes that prefix.
After removing its sign, step 1 must vanish. For each step-2
choice the same recursion now applied to the canonical jet gives
the following finite check.

| Step 2 | Normalized Z at 423 for s = 1 | For s = −1 |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| 2 | 0 | 0 |

More precisely, with step-2 trit b the relative tangent change
adds only $bs e_{414}$ to Z through 423, checked in the same
three cases by the replay. These relative changes preserve P,Q,A
up to the sign action in
§8. Steps after 17 cannot change the parent through 423 by its
displayed support. Hence the square at 423 after any normalization
reads the required label. Substitution is linear in the parent
and earlier slots through 404 are fixed by the signature here.
Equivalently the reading is a centered square with coefficients
chosen by the child. [prefix.py](prefix.py) implements this
elimination, checks all three relative choices on the twelve
points for each sign, and tests individual changes through step 17.

**Necessity of 1269.** Keep E through 1268. Steps 17 through
25 leave that prefix fixed. They can translate Z by any $qQ$
without changing A,P,Q. In fact the pivot at $406+h$ has nonzero
slope $406Z_{406}$ and lets us prescribe successive degrees 423
through 431. Earlier terms move later. Thus all three translates
share the same visible child. An orbit-constant reader on them
has a common value $F(q)$ at $Z\pm A+qQ$ by the first orbit.
The second forces $F(q-s)=F(q+s)$ for every q. All three values
coincide, ruling out separation even with vector outputs.
The first distinguishing E slot for these translations is exactly
1269. Run `python3 -B prefix.py` here for the finite checks.

**Cost of choosing the polynomial.** The [menu theorem](../lifts29/README.md#exact-menu-sizes)
gives nine choices for quadratics, or two when higher degree is
allowed. The same sizes work at the shorter endpoints. The shear
c is determined at 1221. The common value of $Y_{423}-cY_{414}$
on the first orbit is determined by the normalization above,
since the relative ambiguity in Z through 423 is confined to
414. Transporting that ambiguity forward adds a multiple of
$e_{414}+ce_{423}$ through 423, which the displayed difference
kills. Thus both menus use only this prefix.
This distinction concerns the number of formulas available to
the reader. The degree bound counts only parent variables.

### 10. Formal comparison

[Lift29](../formal29/README.md) proves the six-step attainment
used in §8 and the three-reading lower bound under the displayed
orbit hypotheses. The arithmetic census, upper bounds and §9
remain research results.

### 11. Selecting a formula or reading the child directly

Cycle 30 · base `e4728979bf40f90815ada9cd5251f99e771cf546` · [Forecast](joint-forecast.md)

For the two mixed signatures of §9 require one constant per orbit.
There are three ways to supply child information. Their sharp
degree costs differ. Degree always means total degree after reducing
each ternary variable by $X^3=X$.

| Child information supplied | Minimum degree | Variables charged |
|---|---:|---|
| Coefficients chosen freely from the child | 2 | Parent |
| One child bit chooses one of two fixed formulas | 4 | Parent |
| One fixed formula reads child and parent together | 3 | All inputs |

For the first two rows the decoder may use the child to interpret
the two distinct values. The joint formula below returns precisely
0 and 1, including when the trigger sign changes. All three rows
use the same precision, E through 1269 and Y through 423.

**One bit.** Write $x=Y_{405},z=Y_{407},p=Y_{414},q=Y_{423}$.
After absorbing the linear sign into u, use a tangent parameter
$f=tG$ with $G=1+ct+kt^2+\cdots$. The signed coordinates satisfy
$x=u-sc,z=-sc$. Set $a=su$ and $T=q-cp$. Then $T=d-\ell a$,
where $\ell=0,1$ labels the two orbits and d is the center in §9.
Select the second formula exactly when $d=2$:
$$
 T+a(T^2-T),\qquad (T-2)^2.
$$
The [two-formula theorem](../lifts30/README.md) expresses both
in parent variables alone through degree four. The useful identities
are $c=Y_{406}z$, $sc=-z$ and $sc^2=Y_{406}-Y_{408}$.
For the lower bound, at each shear one formula must serve two
of the three translations. Its cubic part on the varying slots
would then force a nonzero multiple of $x(q-cp)^2$ in the terms
linear in x and quadratic in p,q. That part fixes the shear.
Two cubics cannot serve all three shears.

**A joint cubic.** The following compressed child coefficients
are raw measurements. In particular the cube positions are essential.
Put $H_i=E_{3i}$, $c=-H_{407}$ and
$g_* = H_{423}-H_{409}-H_{411}$. Then
$$
 \boxed{\ell=(x-z)\big(g_*-s q-z p-c H_{414}\big).}
$$
This reads five E coefficients, four Y coefficients and the sign.
It avoids choosing a normalizing substitution.

To prove the formula, use the canonical E of §9. Its cube root
after substitution, through degree 423, is
$H=f^{378}-f^{402}-f^{406}+f^{408}$.
Write $G_i=[t^i]G$. Then
$$
 H_{407}=-c,\qquad H_{409}=-G_3,\qquad
 H_{411}=G_3+ck-c-G_5.
$$
Indeed $G^{405}$ is constant through degree 80, so the three
powers beginning at 402,406,408 use $G^{-3},G,G^3$ in this
window. The 378th power has no term in these three slots.

Let Z denote the actual affine origin of §9. The common terms
cancel in
$$
 D=Z(f)/s-H=f^{324}-f^{378}+f^{408}-f^{422}
 \pmod{t^{424}}.
$$
Thus $D_{414}=k$ and $D_{423}=G_5+c$, giving
$D_{423}-cD_{414}=-H_{409}-H_{411}$.
Adding the parent directions to Z changes the last difference
by $-\ell u$ in $sY-H$, since the b direction cancels.
Consequently $g_*-sq+scp-cH_{414}=\ell u$. Use $sc=-z$
and multiply by $x-z=u$ to conclude.

**Why a joint quadratic fails.** Fix a mixed signature. On fixing
the child, the homogeneous quadratic part in the parent of any
joint quadratic is independent of that child. Denote its polar
form by B. For each shear c, constancy along the b direction
forces $P+cQ$ to pair to zero with itself and with both A and
$A-sQ$ by comparing the two signs of u. Here A,P,Q are the
directions of §8 truncated at 423. Hence Q lies in the radical
on their span as soon as two distinct shears are required. On each
translated fiber the dependence in direction Q is then linear
with constant slope. Constancy at opposite u on each of the two
orbits forces the slope to vanish. Points differing only by Q
therefore collide. This also rules out quadratic outputs with
child-dependent interpretation.

Run `python3 -B joint.py` here. It checks both labels on all
24 canonical points under the 243 compositions of the first five
steps and each nontrivial single step from 6 through 17. The
identities above cover arbitrary compositions. These are research
arguments. [Lift30](../formal30/README.md) verifies the §9
translation obstruction, the centered square with supplied
parameters and the parent precision obstruction under the orbit
hypotheses. [Lift31](../formal31/README.md) proves the joint label
given seven coefficient identities and the obstruction for a shared
bilinear second difference at two shears. [Lift32](../formal32/README.md)
derives those seven identities for every tangent polynomial and
applies the cubic to the two substituted canonical orbits. The
identification of these models with arithmetic histories and the
conversion of general quadratic syntax remain external.

### 12. How many positions must the cubic read?

Cycle 31 · base `9bbacc3f80a0f0da3b9930f557f477ace2288886` · [Forecast](sparse-forecast.md) · [Replay](sparse.txt)

Keep the mixed orbits, sharp prefixes and canonical labels
$\ell=0,1$ of §11. Count fixed raw positions or fixed ternary
linear forms on the two series together. All choices are made
before seeing the series. For a fixed sign the costs are sharp.

| Decoder | Raw positions | Joint linear forms |
|---|---:|---:|
| Arbitrary | 7 | 3 |
| Polynomial of degree at most three | 8 | 4 |

The sign is supplied separately. If the same cubic must work for
both signs and s counts as a variable of degree one, the sharp
raw cost rises to **nine plus the sign**. These bounds concern
the specified labels. A decoder allowed to reinterpret its output
using further child data would have a different information budget.

**Upper bounds.** Write
$$
 L=H_{423}-H_{409}-H_{411}-s q,\quad
 M=s p-H_{414},\quad R=L+cM.
$$
Section 11 gives $R=u\ell$. Thus $R^2$ recovers the label from
$L,M,c$ alone. These use seven positions. For a cubic also read
$u=x+sc$, a linear form at fixed sign. This adds only x to the
raw budget. For variable s use the ninth slot $z=-sc$ as in §11.

**A family inside the prefixes.** Lower bounds must allow every
other position. Use $G_2=0$ in §11 and prescribe
$$
 H_{409}=a,\quad H_{411}=b,\quad H_{414}=h,\quad H_{423}=r,
$$
setting the other entries from 409 through 423 to zero. This is
possible by the triangular pivots of §9. Here b names a child
coefficient. The free parent direction at 414 lets us prescribe
p independently. Equivalently choose $c,a,b,h,p,q$ freely,
$u=\pm1$, and either label, then set
$$
 r=u\ell+a+b+s q+c(h-sp).
$$
Indeed $G_3=-a,G_4=0,G_5=-a-c-b$. In the signed difference D
of §11 the entries at 411,414,417,420,423 are respectively
$c,0,-a,0,-a-b$. The varying positions in this family are

| Index i | Child $H_i$ | Parent $Y_i$ |
|---|---|---|
| 405 | 0 | $x=u-sc$ |
| 407 | $-c$ | $z=-sc$ |
| 408 | $1-c^2$ | $-s(1+c^2)$ |
| 409 | a | $sa$ |
| 411 | b | $s(b+c)$ |
| 414 | h | p |
| 417 | 0 | $-sa$ |
| 423 | r | q |

All other entries are fixed given s. In particular earlier
noncube positions in E cannot substitute for any reading here.

**Raw lower bounds.** At fixed nonzero c and fixed u, changing
the label can be hidden in any one of $a,b,h,p,q,r$ by solving
the displayed equation for that variable. Thus one position from
each of the six groups is necessary. With just those positions
one can vary c while holding the readings fixed, adjusting b if
only $s(b+c)$ is seen. Choose $h-sp$ so the resulting R changes
from zero to u. This works even if x is also read: take distinct
shears and opposite u giving the same x, start at zero and choose
the slope to give the second u. A duplicate in the a group adds
no information at fixed sign.

With seven slots a cubic cannot succeed. The case including x
was excluded above. Otherwise fix s and set $a=b=h=q=0$.
Then $L=r,M=sp$, and for each c all pairs $L,M$ occur by choosing
u and the label. The required output is $(L+cM)^2$. In a cubic
without x the coefficient of $M^2$ in the reduced polynomial
can depend on $c^2$ via slot 408. To see the obstruction one
must track **both** mixed and square coefficients. With only one
extra slot beyond the six groups, the coefficients of $LM$ and
$M^2$ would both have to be affine in that single extra trit.
The three pairs $(-c,c^2)$ are not collinear. For the b group
use b as the free coordinate if b is read, and otherwise hold
$b+c=0$ instead. This only translates L and leaves the quadratic
coefficients unchanged.

Here are two ways to reach eight at fixed sign. Besides the
cubic using x, read c and slot 408 to supply $c^2$ directly.
Then $L^2-cLM+c^2M^2$ has degree at most three in the readings.

**Sign as an input.** Test the full eight-position budget on the
same family. Up to signs and terms affine in s, the available
coordinates besides $h,p,q,r$ are
$$
 x,a,A=sa,b,B=s(b+c),c,z,C=c^2,Z=sc^2.
$$
Four of these nine must include an a and a b representative.
This gives $\binom94-2\binom74+\binom54=61$ choices, covering
smaller sets by padding. For each, [sparse.py](sparse.py)
evaluates all monomials of degree at most three including s on
all 5,832 rows. In every case adjoining the label column raises
the ternary rank by one. The script packs the positive and negative
supports separately and eliminates columns by highest nonzero row.
It also verifies all 486 transported origins in the table directly
by substitution. Run here with assertions enabled.

~~~sh
set -eo pipefail
python3 -B sparse.py | diff -u sparse.txt -
~~~

**Linear lower bounds.** Restrict to $a=b=h=q=0$ at fixed s.
The image of any linear measurement list has the form
$$
 T(c,u)+A L+B M,
$$
where A and B now denote output vectors. Fix u. If A vanishes
the labels coincide. If $B=cA$ for some c the two images collapse
to points for that shear, but for any other shear both labels
sweep out the same line. Thus A and B must be independent.
In two dimensions the lines of opposite labels at different
shears intersect, excluding two readings.

In three dimensions let W be the plane spanned by A,B. For
each shear and u both label lines lie in one coset of W.
Different shears must use disjoint sets of cosets by the same
intersection argument. There are only three cosets. Thus each
shear has one coset shared by both u. On that plane the two
signs give transverse coordinates $\pm t$ for the first label
and $\pm(t+1)$ for the second, measured relative to the midpoint
of the two origins by the form $L+cM$. Disjointness forces one
pair to be zero and the other to be the two units. These lines
cover the plane, so the quadratic part there must be
$\pm(L+cM)^2$, using common axes A,B.

For a cubic the three restricted quadratic parts depend affinely
on the coset coordinate. Translating the origin within each plane
does not affect this statement since the restrictions have reduced
degree two. Their sum must therefore vanish. The three squares
for $c=0,1,2$ are linearly independent by the Vandermonde matrix.
This rules out a cubic in three readings and proves the table.
The bounds in this section are research results.

### 13. Fixed linear readings across both signs

Cycle 32 · base `c2027239c567e188e245f9e985e1a7eea5f11015` · [Forecast](uniform-forecast.md)

Keep the two original mixed classes of §11 and the prefixes through
1269 and 423. A reading is one fixed ternary linear form in these
coefficients. Use one decoder on both signs and require the canonical
labels 0 and 1. A supplied sign costs one variable of degree one,
listed separately from the readings. All four minima are sharp,
even if a form can use both arcs.

| Decoder | Sign supplied | No sign supplied |
|---|---:|---:|
| Arbitrary | 5 | 6 |
| Cubic | 7 | 8 |

**Constructions.** Use the child readings
$g=H_{423}-H_{409}-H_{411}, h=H_{414}, c=-H_{407}$
and parent readings $q=Y_{423},p=Y_{414}$. Then
$R=g-sq+scp-ch=u\ell$ by §11. Return $R^2$ for unrestricted
decoding. For the cubic add two parent readings $z=Y_{407}$ and
$u=Y_{405}-Y_{407}$. Return $u(g-sq-zp-ch)$. Without a supplied
sign add the parent reading $-Y_{406}=s$. Each form thus reads
only one arc. With sign supplied one can also reverse the split and use four
child and three parent readings.

**Four independent directions.** Count the sign as a reading
if supplied, since it too is linear. Use the §12 family with
$a=b=0$. Write $y=(r,q,p,h)$ and
$$
 n_{s,c}=(1,-s,sc,-c).
$$
At fixed $(s,c,u)$ the two inputs are the entire parallel
hyperplanes $n_{s,c}y=0,u$ respectively. The reading vector has
the form $Ay+T(s,c,u)$ with A fixed and T affine in u with a
fixed slope. Any kernel vector of A must be killed by all six
normals, since otherwise translating by a multiple would swap
labels somewhere. The normals span four dimensions. By an
invertible linear change of readings we therefore observe
$$
 Y=y+B(s,c,u),\qquad t=t(s,c,u)
$$
with four Y coordinates and the remaining readings t independent
of y. If two different $(s,c)$ share a t value, their independent
normals allow opposite labels at the same Y. Thus six distinct
classes require at least two further trits. This proves the
unrestricted bounds.

**What a cubic forces.** Suppose there are only seven readings
in total, padding with zeros if necessary. Thus t has three
coordinates. A reduced cubic in $Y,t$ has a cubic part in Y
independent of t. On any fixed slice it is constant on each of
the two hyperplanes. Choose the normal as first coordinate.
For a monomial of positive degree in the remaining coordinates
its coefficient vanishes at both first-coordinate values. Thus
the only possible terms of degree three in Y have the squared
normal times a transverse linear form. This argument uses
reduction by $X^3=X$, which only lowers degree. Choose two
independent normals as the first two axes in a common basis.
No reduced cubic monomial contains both squares. Hence the cubic
part in Y vanishes. The quadratic part Q is affine in t and on
each slice is a scalar multiple of the squared normal, by the
same two-root argument.

The six squared normals are independent. Their coefficient
columns contain, up to nonzero factors, the six functions
$1,s,c,sc,c^2,sc^2$ on the six classes. If t ignores u, each
class gives both signs of u in one Y space. Projecting the two
labels along the normal gives two disjoint sets of the form
$e\pm b$ and $e\pm(b+1)$, since B has fixed slope in u.
Together they cover the field and one is a singleton. Hence Q
is a nonzero signed square in every class. Six independent
values cannot lie in the span of four coefficient matrices.

Otherwise normalize t to $(v,d_1,d_2)$ with $v=u+f(s,c)$
and d independent of u. The six d pairs are distinct, since
two two-element sets of v intersect. Differencing Q in u
shows its v coefficient is proportional to every squared
normal, hence zero. If some Q values remain nonzero they are
independent. In fact at least four values must be zero:
the affine image of a plane has dimension at most two, and
once zero occurs its span has dimension at most two. Four
distinct points cannot lie on a ternary line. Therefore Q
vanishes everywhere on this plane.

The linear coefficient of Y must now be $u n_{s,c}$ by
subtracting the two labels. It is quadratic at most in t.
Taking the odd part in u shows
$$
 \langle 1,s,c,sc\rangle=\langle 1,d_1,d_2,f\rangle,
$$
since the odd part divided by u lies in the right side and
the four normal components are independent. Modulo constants,
d is a rank-two projection of $(s,c,sc)$. Every direction with
nonzero first component is a difference between opposite signs,
since the sum and difference of their c values vary freely.
Within one sign the differences cover $(0,1,\pm1)$. Thus the
only possible kernel lines are the c and sc axes.

After affine changes we have $(d_1,d_2)=(s,d)$ with d either
c or sc, and $v=u+\lambda sd$ with nonzero $\lambda$.
A coefficient must supply $ud$ up to sign. Only the monomial
$vd$ can supply its odd part, and including it introduces
$\lambda sd^2$. No other quadratic monomial has this term
in its even part, since $v^2$ averages to $1+\lambda^2d^2$.
This contradiction proves the cubic bounds.

**Allocation between arcs.** Suppose the readings are separate
and s is supplied. The four directions already require two
readings per arc. With only two child readings, t can use at
most $s,u,sc,sc^2$ and constants on our family, even with all
parent positions. If t ignores u the six-square contradiction
still applies. Otherwise grant all four displayed inputs. Q is
independent of u as before. Summing Q over signs at fixed c
gives a constant lying in each of three disjoint spans of pairs
of squared normals. Thus Q vanishes. But the odd coefficients
cannot supply c from $1,s,sc,sc^2$.

With only three parent readings, grant every child position.
Besides $s,c,c^2$ we have at most one extra coordinate. If it
ignores u the span for Q has dimension at most five. Otherwise
normalize it to $v=u+\alpha sc+\beta sc^2$ by subtracting
known affine terms. Now differencing Q over signs at fixed c
forces zero by the same independent-pairs argument. The odd
coefficients need sc, so $\beta=0$ and $\alpha\ne0$. This leaves a second optimal construction. Read $x=Y_{405}$
instead of u and z, and add $C=1-H_{408}=c^2$ using the raw
child slot with a constant adjustment. Indeed the contributions
of $G_2$ cancel at 408 in §11. Since $x=u-sc$,
$$
 \ell=(x+sc)g-(sx+c)q+(x^2-1-C)p-(xc+sC)h.
$$
Thus the two optimal splits are exactly three and four readings
in either order. The same allocation restrictions hold when the
sign is obtained as an additional separate reading if its source
is specified as $-Y_{406}$.

**Replay.** Run `python3 -B uniform.py` here. It checks both
ranks, all thirteen projection kernels and the quadratic obstruction
on the two surviving planes. It checks the maps on 5,832 restricted
inputs and 6,408 transports. The proofs use all parameter changes
under the orbit hypotheses of §11 and are external to Lean.

### 14. When the sign selects the decoder

Cycle 33 · base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70` · [Forecast](selection-forecast.md)

Keep the prefixes through 1269 and 423 and the two mixed classes.
The sign s is supplied separately. A decoder may now use a different
polynomial for each sign. Degree counts only the linear readings.
A fixed reading uses the same coefficients at both signs. A mixed
reading can use coefficients from both arcs.

| Information available | Lookup | Cubic |
|---|---:|---:|
| Fixed readings, one polynomial counting s in its degree (§13) | 5 | 7 |
| Fixed readings, sign selects decoder | 5 | 6 |
| Sign selects readings and decoder, each reading on one arc | 5 | 6 |
| Sign selects readings and decoder, mixing allowed | 3 | 4 |

In the lookup column degree is unrestricted. More generally let
a be the number of reading positions allowed to change with s
and b the number allowed to mix arcs. If we can choose which
positions get each permission, the saving from the second row is
exactly $\min(2,a,b)$ in either column.

**Construction.** With the notation of §13, first read $g,h,q,p$.
The sign selects the two combinations
$$
 L_s=g-sq,\qquad M_s=sp-h.
$$
Read c as well and return $(L_s+cM_s)^2$. For a cubic also
read $u=x-z$ and return $u(L_s+cM_s)$. In this model multiplication
by s is free within a selected formula. Replace either pair of
readings by its selected combination to save one, or both to save
two. All these maps have the claimed labels by §11.

**Lower bound for a single sign.** As in §13 restrict to the
family $a=b=0$ of §12, where these letters denote the two child
coefficients, independent of the budgets above. On $y=(r,h,q,p)$
the target hyperplanes have normals
$$
 n_{s,c}=(1,-c,-s,sc).
$$
At each c and each unit u the two whole hyperplanes
$n_{s,c}y=0,u$ occur. Let $V_s$ be the row space of the readings
restricted to y, of rank $k_s$. Its kernel must preserve each
hyperplane, so $V_s$ contains the two-dimensional span $W_s$
of these normals. Here and below kernel means the common kernel
of the rows.

After a linear change of outputs the first $k_s$ readings sweep
out a full space as y varies. They are independent linear forms
in y plus translations affine in u at fixed c. The other readings
t depend only on c and u. Distinct c require disjoint sets of t
values. Otherwise the two independent normals allow opposite
labels at a common output. Thus a lookup needs at least $k_s+1$
readings.

A cubic needs at least $k_s+2$. With just one t each shear must
use one value for both signs of u. In the first $k_s$ coordinates,
projecting along the normal gives two pairs of levels
$e\pm d$ and $e\pm(d+1)$ as in §13. Disjointness forces one
singleton and one complementary pair. These fill the space by
parallel hyperplanes. Thus the quadratic part at that t is a
nonzero signed square of the normal. The three quadratic parts
must sum to zero since each coefficient is affine in t. Pulling
back to y gives three independent squares: in the two axes
$L_s,M_s$ their coefficients are $(1,2c,c^2)$ up to sign.
This is impossible.

**Rank cost of the two permissions.** The spaces $W_+,W_-$
are complementary graphs of opposite isomorphisms between the
two arc coordinate planes. Their sum has dimension four. Stacking
the two designs adds at most a rows to either rank. Hence
$k_s\ge4-a$. Within each $V_s$, the rows supported on one arc
span a space of codimension at most b. Each projection of $V_s$
onto an arc plane is onto, so its intersection with each plane
has dimension $k_s-2$. Consequently $k_s-b\le2(k_s-2)$,
or $k_s\ge4-b$. Together with $k_s\ge2$ these inequalities prove
the exact savings, including when mixing cannot help.

**If the permissions must be disjoint.** Two savings would force
$V_s=W_s$ for both signs. These spaces share no nonzero vector
and contain no nonzero single-arc vector. Thus two savings are
impossible under disjoint permissions. One saving is possible
precisely when both budgets are positive and their sum is at
least three.

To see sufficiency, keep c and, for a cubic, u as before. Write
$A=L_+$ and $B=M_-$. With two fixed mixed readings A,B, add
p at the positive sign or q at the negative sign. These supply
$M_+=B+2p$ or $L_-=A+2q$. Alternatively read just $A+B$
as a fixed mixed reading and select the two single-arc readings
$h,p$ or $g,q$ respectively. Both designs recover $L_s,M_s$.

For necessity consider one permission of each kind, on different
rows. One saving forces both ranks to be three. Their intersection
K has dimension two and must be spanned by the fixed rows. Since
at most one fixed row is mixed, K contains a nonzero single-arc
vector. Each $V_s$ contains just one line on each arc, and the
graph $W_s$ pairs these lines. Since the two graphs differ only
by a sign, a shared line on one arc forces the shared line on
the other. Every single-arc row of either design then belongs to
K. The one variable row cannot raise the rank to three.

**Replay.** Run `python3 -B selection.py` here. The check enumerates
all sixteen pairs of rank-three spaces, including the four with
a shared single-arc direction. It exercises five designs with both
decoders on 5,832 restricted inputs and 6,408 transports. The cost
proofs are research arguments. [Lift32](../formal32/README.md)
verifies the underlying cubic on substituted canonical models.

### 15. What the mixed label remembers about the word

Cycle 33 · base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70` · [Forecast](histories-forecast.md)

**The cubic detects the presence of an initial zero.** Assume that
the full child lies in one of the two mixed classes of §8. Membership
here uses the low signature and the orbit of E through 1295. Under
this promise the following are all the histories, with $n\ge0$.

| Signature | Word | Label when n = 0 | Label when n ≥ 1 |
|---|---|---:|---:|
| 1110000 | $0^n$ followed by `21221111122` | 1 | 0 |
| 2110000 | $0^n$ followed by `12112222211` | 1 | 0 |

For example the first word and the same word prefixed by a zero
can have identical measured children after transport to the least
representative. Their parent orbits are disjoint. The cubic on
the shorter prefixes of §11 distinguishes them in every parameter.
Even the full joint orbit cannot distinguish one positive zero
count from another within either row. All those histories transport
to the same six parent tails at the same child. Deciding the initial
promise from the shorter prefixes is a separate question.

**Finite verification.** [histories.py](histories.py) uses the
[degree-215 machine](../lifts25/words.py) through seven units.
It visits 104 distinct initial states, the last fixed under another
zero. Retain all $104\cdot128$ word prefixes in the 4,622 groups
with identical response data. Extend each group by all sixteen
four-unit suffixes using the [cycle 24 calculation](../lifts24/README.md).
Keep ties of the specified signatures. For each raw jet transport
to the [cycle 28 child](../lifts28/README.md) using both signs and
the elementary substitutions. Reject an empty transport set.
Check the common early parent polynomial and compare the entire
set of transported tails with each listed orbit. Independently
evaluate the cubic before transport. Both methods give the table
above. For each sign the positive counts give nine distinct raw
joint jets and the unprefixed case gives one.

Run `python3 -B histories.py` here. The check asserts equality of
the full sets of suffixes and zero counts, then uses the fixed
state to cover every larger count. Its arithmetic input and the
completeness of the transport search are external to Lean.
[Lift33](../formal33/README.md) checks membership of all 24 literal
parent records and proves their joint labels under common order-one
polynomial substitutions. The same reading depends on only a finite
prefix of an invertible series, so truncating that series above the
last measured degree suffices.

### 16. Realization when the word length varies

Cycle 33 · [Sparse realization theorem and construction](../cost33/realization.md)

The fixed-length fibers in §1 can exclude many formal solutions.
Here we change the measurement and let the word length grow.
Fix the first unit $-\lambda$ and append n unit pairs. Set $N=3^n$.
Read coefficients of the first and second responses at degrees
$$
 3N-N/3^i,\qquad 5N-N/3^i,\qquad 0\le i\le m
$$
for fixed $m\ge1$ and $n\ge m$. This includes the constant
$\lambda$ of the first list and a free constant in the second.
These are sparse coefficients in word coordinates. No parameter
change or tie condition is imposed.

**Theorem and counting consequence.** Every assignment of the
$2m+1$ free trits occurs at every sufficiently large n. In fact,
among all $4^n$ continuations the proportion realizing any one
assignment converges exponentially in n to $3^{-(2m+1)}$ for
fixed m. Thus any fixed selection of the free trits approaches
independent uniform trits.

For existence, the [pair action](../cost33/realization.md#the-pair-action)
uses a variable x marking the slot index and truncates after
$x^m$. Each of the four pairs is a permutation of the
$D=3^{2m+1}$ states. On the fiber where the second constant
vanishes there are two elementary adjustments at each order.
They preserve the lower coefficients. Balanced commutators give
an explicit common length bound
$$
 B=M+2+176M\sum_{j=1}^m j^2,
$$
where M is three times the smallest power of three strictly
greater than m. The same bound works from **any** state. In
the [prefix construction](../cost33/realization.md#exact-lengths)
one can bring any starting second constant to zero in any
prescribed number of pairs at least two. The subsequent adjustments
work from any point of the zero fiber. Padding by an identity
word gives the exact length.

For the counting assertion let P be the average of the four
permutation matrices. It preserves the uniform distribution and
every entry of $P^B$ is at least $4^{-B}$. With J the matrix
of uniform rows and $\delta=D4^{-B}$, write
$$
 P^B=\delta J+(1-\delta)R
$$
for a doubly stochastic R. The uniform part cancels on differences
of probability rows. The remaining stochastic matrix cannot
increase their total variation distance. Consequently the error
after n pairs in total variation is at most
$(1-\delta)^{\lfloor n/B\rfloor}$. The argument requires no
independence assumption about the measured trits.

**How long must the word be?** Counting alone requires
$4^n\ge3^{2m+1}$. The construction gives an upper bound of
order $m^4$. Neither the convergence rate nor this upper bound
is claimed sharp. At $m=n$ the final second slot is zero and
full coverage is impossible. The theorem therefore leaves open
how quickly the measured width may grow with the word. It also
leaves the simultaneous realization of dense jets and prescribed
midpoint coefficients open.

### 17. Recognizing the mixed child

Cycle 34 · base `10d3a1ec2ba208e1b738b36e845e1be25e8efe46` · [Forecasts](recognition-forecast.md)

Section 15 assumed membership. Here the input is **any** arithmetic
tie of §1 with either low signature in §15. The target is membership
of the full child in the corresponding mixed orbit through 1295.
All endpoints below are inclusive. Act on both series by the same
invertible substitution.

| Information given | Sharp recognition endpoint |
|---|---|
| Child E alone | 1288 |
| E through any degree from 1260 to 1287 | Parent Y through 420 |
| Y through 420 | E through 1260 |

Thus the observations through 1269 and 423 in §11 can both
**recognize** membership and, on acceptance, **decode** the
initial-zero predicate. The child by itself at 1269 cannot even
decide membership. We do not claim 1260 is necessary with a longer
parent.

**The competing histories.** Normalize E to the mixed representative
of §9 through 1260. Reject if this is impossible. In any successful
normalization read the transported coefficient at 420.

| Signature | Accepted suffix | Closest outside suffix | Accepted value | Outside value |
|---|---|---|---:|---:|
| 1110000 | 21221111122 | 21221111222 | 0 | 2 |
| 2110000 | 12112222211 | 12112222111 | 0 | 1 |

Each row allows every initial zero count. Only unit nine changes.
The early parent through 419 can coincide even with E supplied
through 1287. Conversely, dropping E to 1259 permits collisions
through parent degree 420. The forecast that child degree 1270
already decides membership failed.

**Exhaustion and sharpness.** Run `python3 -B recognition.py`
here. [The check](recognition.py) uses the full §15 input generator
before filtering for mixed membership. For each sign there are
109 distinct raw E jets. After the best change of parameter the
first mismatch with the target has the following distribution.

| First mismatch | 1134 | 1188 | 1288 | None through 1295 |
|---|---:|---:|---:|---:|
| Raw jets per sign | 77 | 12 | 10 | 10 |

A common prefix in arbitrary parameters can be moved to the
target prefix by composing with the inverse parameter of the target.
Hence one may fix the target and move only the competitor. Low g
is unchanged by the [support bounds](../lifts24/README.md). Try
both signs and then the steps $t+c t^{h+1}$ for increasing h.
These exhaust all substitutions by matching one new coefficient
at a time. The term of degree i can first change at
$i+h3^{v_3(i)}$ or later, even after earlier steps, by factoring
out the Frobenius power. Prune only a mismatch below every such
bound. For each sign ordinary polynomial composition also verifies
the printed collision through 1287.

For the last two columns of the mismatch distribution, keep
every raw parent and continue varying steps until both measured
prefixes are fixed. The check uses 104 initial states per suffix,
including the fixed point. With E normalized through 1260 or 1287
there are six possible parents through 420 on each side. Their
420 values are as displayed, and the sets overlap after truncating
to 419. With E through 1259 the two sets of 18 parents through 420
coincide. These collisions prove the lower bounds for arbitrary
readers. The results rely on the same arithmetic windows and
finite enumeration as §15.

### 18. Mixing at growing sparse width

Cycle 34 · [Control forecast](mixing-forecast.md) · [Linear construction](../cost34/coverage.md)

For the sparse coordinates of §16, **linear length suffices for
full coverage and cubic length suffices for mixing** at fixed
total variation tolerance. These are different statements. We
do not claim the second exponent is sharp.

Fix $m\ge4$, either first sign, $D=3^{2m+1}$ states, and put
$B=20m-38$. Let P average the four pair permutations on functions
and let $\pi$ be uniform. For a point start a after n independent
uniform pairs,
$$
 \|P^n(a,\cdot)-\pi\|_{\rm TV}
 \le \tfrac12\sqrt{D-1}
 \left(1-\frac1{8748B}\right)^{\lfloor n/B\rfloor/2}.
$$
In particular the error tends to zero when $m=o(n^{1/3})$.
The bound in §16 used the probability of a single prescribed
word. Here we use many different words from the new construction.

**A common random control.** Let S consist of the starts agreeing
with the initial state through slot three of both arrays. It has
mass $1/2187$. There is a probability distribution on length-B
words, independent of the starting point in S, that gives exactly
uniform output from *each* such point. This auxiliary distribution
need not sample the four pairs uniformly.

To see this, choose the desired final second constant z uniformly.
Reserve the last single pair of the construction if z is nonzero.
Undoing it takes the z fiber bijectively onto the zero fiber.
In that zero fiber choose uniformly the five slots
$X_1,X_2,Y_1,Y_2,Y_3$. Set $X_3=0$ temporarily. Use the construction's
terminal loops, zero controls and padding to solve backwards for
the prefix through slot three. Every point of S follows that same
low computation. The terminal loops preserve differences
$\Delta X\in(x^3)$ and $\Delta Y\in(x^4)$ in both directions,
since the contribution of X to the second component carries x.
This is why the five slots are chosen **before** the final pair.

Now choose the two blocks of controls uniformly and independently.
For each fixed starting point the first $m-3$ controls give every
$Y_4,\ldots,Y_m$ once after the middle map and the fixed second
diagonal action. The second $m-2$ then give every
$X_3,\ldots,X_m$ once without changing Y. These are precisely
the two invertible systems of the linear construction. Thus the
remaining slots are uniform, regardless of the higher starting
coefficients. Applying the reserved maps gives the claim.
[The finite check](mixing.py) tests all 19683 control words at
$m=4$ on each of nine starts for each sign. Run
`python3 -B mixing.py` from this directory.

**Comparison with ordinary sampling.** Use the uniform probability
norm on functions. For a pullback U by any one pair and any g,
$$
 \|(U-P)g\|_2^2\le4(\|g\|_2^2-\|Pg\|_2^2)
$$
by averaging the left side over the four isometries. For any word
w of length B, telescope its pullback $U_w$ against $P^B$,
replacing letters from the right. The B differences have the
form $(U-P)P^i f$ preceded by isometries. Cauchy–Schwarz gives
$$
 \|U_w f-P^B f\|_2^2
 \le4B(\|f\|_2^2-\|P^B f\|_2^2).
$$
Average over the common control and restrict the left sum to S.
At each such start the expected squared difference is at least
$\operatorname{Var}_\pi f$. Hence the left side after averaging
is at least $\operatorname{Var}_\pi f/2187$. This proves the stated
squared contraction on mean-zero functions. The adjoint has the
same norm there. Iterate on the centered point density, of norm
$\sqrt{D-1}$, and use the probability norm comparison to get the
displayed estimate. No reversibility hypothesis is needed.

This concerns the growing **sparse** projection in word coordinates.
Simultaneous dense measurements and midpoint constraints remain open.

### 19. The full recognition tradeoff

Cycle 35 · base `e6419552126ddee2522d81a361bdd2993674d310` ·
[Forecast](tradeoff-forecast.md)

In §17 keep the full width-81 membership question, both possible
low signatures and the same arithmetic domain. The least inclusive
child endpoint has just two values.

| Parent precision available | Least E endpoint |
|---|---:|
| None, or through any degree at most 419 | 1288 |
| Through any degree from 420 to 431 | 1260 |

Section 17 proves the first row and sufficiency in the second.
For the missing lower bound take the two unprefixed outside
suffixes of §17. In each case a single substitution makes E agree
through 1259 with the chosen representative and the parent agree
through **431** with a genuine member above that representative.

Here is why giving the reader twelve more parent slots after 419
does not eliminate this obstruction. Start with an agreement through
419 over child degree 1259. Once steps below height 14 are fixed,
a step of height h from 14 through 25 leaves the child unchanged
through 1259. The first possible changes from 1134, 1206 and 1218
are at 1134 + 81h, 1206 + 9h and 1218 + 3h. On the parent the
first change is at 406 + h, with nonzero slope from degree 406.
The terms at 324, 402 and 405 move later by Frobenius. Thus one
can match 420 through 431 successively. The [witness check](tradeoff.py)
finds the starting agreement, tests all three choices at each of
these pivots, checks against the twelve canonical parents per sign
and recomposes the child independently. Run `python3 -B tradeoff.py`
here. The witnesses first differ at child degree 1260 in those
parameters. They are outsiders by the full transport test of §17.

### 20. How many random pairs are necessary?

Cycle 35 · [Block forecast](entropy-forecast.md) ·
[Exact counts](entropy.txt)

Use the sparse states of §18 and independent uniform unit pairs.
There are two different lower bounds. Complete coverage requires
at least $(1.9035\ldots)m-O(1)$ pairs, with the exact constant
below. For **any fixed total variation tolerance below one**,
mixing requires at least $(1.947-o(1))m$ pairs. The latter is a
bound on typical mass. Neither result proves a gap between the
actual coverage and mixing times.

**Count actions instead of words.** At a fixed starting second
constant z, an eight-pair block acts by a polynomial affine map
on X,Y. Retain the two linear columns and the translation, without
truncating the products. Group equal maps by ending constant.
For either first sign the numbers, ordered by 0,1,2, are
$$
 L=\begin{pmatrix}2791&4530&4530\\2339&3910&3487\\2339&3487&3910\end{pmatrix}.
$$
Applying these maps to actual jets can identify further outputs.
The row sums of powers of L bound the number of outputs at block
lengths. On vectors constant on the last two states this reduces to
$\left(\begin{smallmatrix}2791&9060\\2339&7397\end{smallmatrix}\right)$.
Its larger eigenvalue $\rho$ has a positive eigenvector, so the
row sums are $O(\rho^k)$ after k blocks. At most seven remaining
pairs change the bound by a constant. Comparing with $3\cdot9^m$
gives the coefficient $8\log 9/\log\rho$ for coverage.

**Typical block information.** For each starting z write $c_z(a)$
for the multiplicity of action a among the $4^8$ equiprobable
blocks. The average conditional information per pair in bits is
$$
 h=2-\frac{\sum_{z,a}c_z(a)\log_2 c_z(a)}{8\cdot3\cdot4^8}
 <1.62735 .
$$
The chain on z adds either sign with equal probability at each
pair. Its eight-step chain has uniform stationary law and contracts
mean-zero functions by $2^{-8}$. For an observed action the
information is $16-\log_2 c_z(a)$. Its centered difference from
its conditional expectation has bounded variance and is orthogonal
to past differences. The sum of the conditional expectations has
variance $O(k)$ as well, by the geometric covariance bound for the
starting constants. Their mean differs from $8kh$ by a bounded
amount from any starting state. Thus total information divided by
$8k$ converges in probability to h.

The next starting constant is determined by the previous action.
Hence the probabilities of action strings factor into precisely
these conditional probabilities. For every $\delta>0$ a set of
at most $2^{n(h+\delta)}$ strings carries probability tending to
one, absorbing any final incomplete block. If $\limsup n/m<\log_2(9)/h$, choose $\delta$ small enough
that $\limsup(n/m)(h+\delta)<\log_2(9)$. The image of these
strings under evaluation then has uniform mass tending to zero. Testing on this image gives
total variation tending to one, proving the claimed lower bound.
The cubic upper bound of §18 still leaves a gap.

Run `python3 -B entropy.py | diff -u entropy.txt -` with pipe failure
propagation. [The enumeration](entropy.py) packs the three columns
in disjoint intervals of length one plus the block length. Each
step raises degree by at most one, and the block begins at degree
zero. The integer bit length of the product of multiplicities
raised to their multiplicities verifies the strict entropy bound.
Even after ignoring q when its updated constant vanishes, there
are collisions at four pairs. From z zero the strings `11112120`
and `22221210` give the same map, with 0 denoting the ignored q.

### 21. Reachable midpoints and typical midpoints

Cycle 35 · [Midpoint construction and seed audit](../mid35/README.md)

In the coordinates of §16 also read $u=A[3M]$, $v=B[5M]$ with
$M=3^n$. The simultaneous realization theorem supplies every one
of the nine pairs over **every** sparse target for $m\ge4$ and
$n\ge30m-45$, even with arbitrary leading zeros. The same unit
strings work for every leading zero count. The construction
interpolates at slot variable one as well as near zero, after
choosing a short prefix. Evaluation at one uses the untruncated
action polynomials. It would be ill-defined on the sparse quotient.

**Under uniform pair sampling the midpoint instead concentrates
at zero.** For every $n\ge2$,
$$
 \Pr[(u,v)\ne(0,0)]\le (15/16)^{\lfloor(n-2)/3\rfloor}.
$$
In fact after five units the [propagation rule](../mid35/README.md#midpoint-propagation-and-a-seed-exception)
is homogeneous and zero is absorbing. With first sign $\ell$ choose
$p=-\ell$. The new values obey
$v'=v-u$ and $u'=qz'v'$, where $z'$ is the updated second
constant. If $z'\ne0$, one choice of q gives $u'=v'$.
Another pair with $p=-\ell$ then kills both. If $z'=0$, repeat
$p=-\ell$ once to obtain a nonzero second constant, choose q
there to equalize, and use the third pair to kill. In either
case the probability of absorption in three steps is at least
$1/16$ from every state. Iterate conditionally. Starting only
after the second pair avoids the exceptional seed term.

Consequently the joint distribution approaches the product of
uniform sparse trits and a point mass on the zero midpoint for
$m=o(n^{1/3})$. Indeed replacing each midpoint by zero changes
total variation by at most the displayed probability. Then use
§18 for the marginal. Even conditional on **any specified sparse
target** in this range the nonzero probability tends uniformly to
zero. The §18 error is $o(1/D)$ since $n/m^2$ dominates m.
Divide the absorption bound by the lower bound $(1-o(1))/D$ on
the probability of that target. This separates existence of a word
from its frequency, including inside the same sparse fiber.
No statement about later offsets follows.

### 22. Exact survival of the midpoint

Cycle 36 · base `b14612eed364c772da6818fade787834ab8d18c2` ·
[Forecasts](survival-forecast.md)

Fix a first unit $-\ell$ after any initial zeros. Append n independent
uniform unit pairs. For $n\ge2$ call a word surviving if the exact
midpoint $(u,v)$ of §21 is nonzero. Survival probability is
asymptotic to $c_\ell(\rho/4)^{n-2}$ with $c_\ell>0$ and
$$
 3.422753679\le\rho\le3.422753680 .
$$
Thus the limiting fraction of survivors retained after one more
pair is about 0.85568842. The following finite rule is exact
even for short words.

Record $z=\ell Y_0$ and the direction $[u:v]$, ordered by
$z=0,1,2$ and within each z by $(1,0),(0,1),(1,1),(2,1)$.
Rename the two incoming digits by multiplying both by $\ell$.
For each of the four choices p,q use
$$
 z'=z-p,\qquad v'=v+pu,\qquad u'=(1+p)u+qz'v'.
$$
Discard zero outputs. Count each other output at its direction.
This defines a twelve by twelve integer matrix T with input rows.
The [printed rows](survival.txt) include multiplicities. This is
the homogeneous transition from [five units onward](../mid35/README.md#midpoint-propagation-and-a-seed-exception).
Use the exceptional seed rule of §21 before starting it.

The five-unit counts for $\ell=1,2$ respectively are
$$
 a_1=(0,0,4,0,0,2,0,2,0,4,0,4),\qquad
 a_2=(0,0,0,4,0,2,0,2,2,3,1,2).
$$
Both have total 16. Since zero is absorbing from here, the
probability at n pairs is exactly $4^{-n}a_\ell T^{n-2}\mathbf1$.
For example at three pairs the two counts are 56 and 62 out of 64.

**Conditioning changes the second constant.** The smallest entry
of $T^7$ is 48. By the Perron theorem the dominant root is simple
and strictly dominant in modulus. Write b for the positive left
eigenvector of mass one and r for the positive right eigenvector
with $br=1$. Then $c_\ell=a_\ell r/16$ and the limiting conditional
law is b. Its marginal on z is as follows.

| z | Lower bound | Upper bound |
|---|---:|---:|
| 0 | 0.318158726 | 0.318158727 |
| 1 | 0.348239551 | 0.348239552 |
| 2 | 0.333601721 | 0.333601722 |

For certification, b is a convex combination of the normalized
rows of $T^{100}$. Bound both the three marginal masses and
$bT\mathbf1$ on those rows by integer division. The
[replay](survival.py) also compares the projective counts with
direct digit iteration through seven pairs at both signs.
Run `python3 -B survival.py | diff -u survival.txt -` here with
pipe failure propagation.

### 23. What survives of sparse uniformity?

For fixed m, or $m=o(n^{1/3})$, conditional on survival at n,
the joint distribution of the projective state and the $2m$
positive sparse slots converges in total variation to
$$
 b\otimes \operatorname{Unif}(\mathbf F_3^{2m}).
$$
In particular the positive slots retain their uniform limit.
The second constant does not. The limiting distance between
the conditional and unconditional **sparse** laws is
$1/3-b(z=0)$, about 0.015175. This comparison forgets the
midpoint direction itself.

**Stationary comparison.** Work with $m\ge4$, projecting down
for smaller widths. Give each surviving labeled transition
$i\to j$ probability $r_j/(\rho r_i)$. This defines a Markov
operator P on the projective state and the positive slots.
Each letter bijects its starting sparse fiber with its ending
fiber by the inverse pair formulas. Hence the product of
$\pi_i=b_i r_i$ and uniform positive slots is stationary.
Write $\mu$ for that product. All nonzero labeled probabilities
are bounded below by a constant independent of m.

**One family of controls.** There is a distribution on words of
length $B=30m-46$ taking every start in a fixed positive-mass
set S to law $\mu$. Every word used survives on S. Take S to
fix the projective state and the sparse slots through four of
the word beginning with the given first digit and four units 1.
It has mass $\pi_i/3^8$ for its state i. By [finite enumeration](lift.py)
all $12\cdot3^8$ projective and low states are reached from
there in exactly 15 pairs. Longer lengths follow by undoing a
fixed padding of pairs with normalized p equal to one, invertible
on both components. Run `python3 -B lift.py | diff -u lift.txt -`
with pipe failure propagation. The [counts](lift.txt) use only
transitions that avoid zero.

Use the [two interpolating blocks](../mid35/README.md#exact-length-realization)
with this 15-pair table in place of the 16-pair prefix. Their
lengths plus the middle triple, suffix and prefix total at most
$30m-81+3+17+15=B$. Pad the prefix to obtain equality.
Here are details ensuring that the random controls work for
every high input over S.

1. Draw the final projective state with law $\pi$. Undo the
   final zero to two pairs that set the second constant. In
   the resulting zero fiber draw $X_1,\ldots,X_3,Y_1,\ldots,Y_4$
   uniformly. Undo the terminal copies of C chosen as in the
   construction to make $Y_1=\ell$ and the second midpoint
   component nonzero. These choices use only the sampled data.
   C and its inverse preserve differences in $(x^4)\times(x^5)$.
2. Complete higher slots by zero for the default backward
   calculation. Reach the required low prefix with midpoint
   direction $[0:1]$. Work with representative $(0,1)$ there.
   The blocks and C are invertible at one. Require the second
   component just after the middle C to be one. The fixed diagonal
   of the last block now sets a nonzero scale for the desired
   final direction before the suffix.
3. Choose the first block's controls uniformly subject to that
   single evaluation at one. The [interpolation identity](../mid35/README.md#interpolation-with-one-extra-height)
   bijects the remaining $m-4$ trits onto the first slots four
   through $m-1$, hence via the middle C onto the second slots
   five through m. Choose the second block uniformly subject to
   its required first midpoint value. Its $m-3$ free trits set
   the first slots four through m bijectively for each preceding
   outcome. The midpoint conditions involve no high sparse slots.
   This yields uniform completions for every fixed starting point
   in S. Applying the reserved suffix gives the claim.

**Contraction.** Put $L(f)=\|f\|_\mu^2-\|Pf\|_\mu^2$. Stationarity
identifies L with the average conditional variance over one
transition. Along any one prescribed surviving letter from a
given base state the uniform fiber mean square of
$f(\text{next})-Pf(\text{current})$ is at most $C L(f)$.
Here C is the reciprocal of the minimum stationary mass of a
labeled base edge. Along a fixed control path the image of the
uniform law on S has density at most $3^8$ relative to its
current uniform fiber, by bijectivity. Telescope from $P^B f$
at the start to f at the end using $P^{B-j}f$ at step j.
Cauchy–Schwarz bounds the mean squared difference by
$$
 3^8 C B \sum_{j=0}^{B-1}L(P^j f)
 =3^8 C B(\|f\|_\mu^2-\|P^B f\|_\mu^2).
$$
Averaging over the controls bounds the same expression below
by $\operatorname{Var}_\mu f$. Thus the argument of §18 gives
total variation error $O(3^m\exp(-c n/m^2))$ from a point start
for some absolute $c>0$, with a fixed two-pair seed allowance.

Finally, from a fixed seed the uniform surviving path law is the
P law reweighted at the endpoint by $1/r_j$ and normalized.
This follows by telescoping the transition probabilities. The
weights are bounded above and away from zero uniformly in m.
They change the limiting base law from $\pi$ to b and leave
each uniform fiber unchanged. Mixtures over surviving seeds
have the same limit. This proves the assertion. The cubic mixing
upper bound in the width remains open to improvement.

### 24. The first positive offset dies faster

The [simultaneous construction](../mid36/README.md) adds two
trits to the target, the coefficients of A at $3M+1$ for no
initial zero and for any positive count. Write their vector as
$\alpha$. The second response at $5M+1$ is always zero from
five units on. Even complete knowledge of the sparse slots and
both midpoint values can leave $\alpha$ ambiguous. For example
`22112` and `22212` give $(1,2)$ and $(2,0)$ for this vector.

Under uniform pair sampling, the survival events of the midpoint
and the offset are asymptotically rare **even relative to one
another**. Given either event, the conditional probability of
the other tends to zero exponentially.

To see this, fix a five-unit seed with $\alpha\ne0$. By the
[offset recurrence](../mid36/README.md#controls-and-recurrence)
both components are multiplied by $p(1+qz')$ in the normalized
notation of §22. This factor is nonzero for both q if $z'=0$,
and just one q otherwise. The count matrix on z is therefore
$$
 L=\begin{pmatrix}0&1&1\\2&0&1\\2&1&0\end{pmatrix}.
$$
The exact probability after k further pairs is
$4^{-k}(L^k\mathbf1)_z$. The positive eigenvalue is
$\lambda=(1+\sqrt{17})/2<\rho$, as seen on vectors constant
on the last two states. The two signs both have nonzero seeds
by the four examples in the construction. Averaging over seeds,
offset survival has order $(\lambda/4)^k$. Dividing by the
midpoint survival probability proves the first direction.

For the converse, from every z there is a three-pair path that
preserves the offset and kills the midpoint regardless of its
direction. Use the three choices $p=-1$ and take $qz'=1$
whenever possible. The first nonzero updated constant occurs
on step one or two, so that step equalizes the two midpoint
components. The next step kills both. Since $L^3$ is strictly
positive, the ratio of the smallest to the largest component
of $L^j\mathbf1$ has a positive lower bound independent of j.
Given survival of the offset for the whole remaining horizon,
the probability of that three-step path is at least this bound
divided by 64 whenever three or more steps remain. Iterating on
disjoint triples proves the other direction. This argument does
not assert independence of the two events or determine their
joint decay exponent.

### 25. Joint escape and a change of base law

Cycle 37 · base `b760d5453bd9503b6c3511f47042190de7446653` · [Forecast](forecast37.md)

Condition on both the midpoint and the vector of offset readings
being nonzero at n pairs. Keep the twelve states of §22, forgetting
the direction of the offset. In the order printed in the
[joint replay](joint37.txt) the transition matrix J counts the same
pairs as T with the additional restriction $1+q(z-p)\ne0$.
Here p,q and z are sign normalized. In particular two admissible
q's with the same projective destination still count twice.
The probability of joint survival is exactly
$$
 4^{-n}c_\ell J^{n-2}\mathbf1,\qquad
 c_1=(0,0,4,0,0,0,0,2,0,2,0,3),\quad
 c_2=(0,0,0,4,0,0,0,2,2,0,1,2).
$$
Indeed the [five-unit calculation](../mid36/low.py) gives these
seed counts and neither zero vector can revive. The graph has
one primitive class since every entry of $J^{13}$ is positive.
The analogous exponent on adding the first positive slot pair
is 21 at either sign. These statements concern the projected
state. In the full process the projective direction of a nonzero
offset is conserved, so one cannot simply assume irreducibility
on all trits.

Let $\sigma$ be the Perron root of J and b its left probability
eigenvector. The exact exponential rate per pair is $\sigma/4$.
Applying the normalized row bounds of §22 to $J^{200}$ gives

| Statistic | Lower | Upper |
|---|---:|---:|
| $\sigma$ | 1.963162411 | 1.963162412 |
| $b(z=0)$ | 0.432493193 | 0.432493194 |
| $b(z=1)$ | 0.283254039 | 0.283254040 |
| $b(z=2)$ | 0.284252766 | 0.284252767 |

Thus relative to conditioning on the midpoint alone the mass
at zero increases by more than eleven percentage points.
Run `python3 -B joint37.py | diff -u joint37.txt -` with pipe failure
propagation here. [The check](joint37.py) compares each state
through seven pairs with the unnormalized recurrence. The
hundredth power gave insufficient precision for nine decimals.

### 26. Uniformity within the joint fibers

At fixed width m the limiting conditional law is again
$b\otimes\operatorname{Unif}(\mathbf F_3^{2m})$, now with b
from §25. In fact for every $\varepsilon>0$ this holds whenever
$m^{3+\varepsilon}=o(n)$.

Use the stationary Markov operator of §23 with J and its positive
right eigenvector. Split functions orthogonally into base functions
and the successive differences between observing i and $i-1$
positive slot pairs. Each difference space is invariant. Given
the lower slots, a labeled transition permutes the new pair,
so its average remains zero. In particular one only needs to
randomize **one** new pair in each comparison.

At the state $z=0,[1:0]$, use the [equal-length alternatives](../mid37/README.md)
of order i. Choose the H and K alternatives independently and
uniformly, including the zero change. They preserve the projective
state and offset survival. Their actions agree below i, and at i
they translate the baseline by all nine vectors exactly once
because H and K send the constant column to independent vectors.
Append a fixed path of length 13 to any desired base endpoint,
sampled with the stationary base probabilities. For fixed input
and endpoint the final lower slots are deterministic and the new
pair uniform. If the input fiber was uniform then each path also
has uniform output on its entire endpoint fiber by bijectivity.

For f in difference space i telescope as in §23, starting from
that uniform input fiber. The cross term between the endpoint f
and the initial $P^B f$ averages to zero by the conditional
uniformity just proved. The endpoint second moment is exactly
$\|f\|^2$. Thus for this common path length B,
$$
 \|f\|^2\le C B(\|f\|^2-\|P^B f\|^2).
$$
There is no density penalty growing with i. The grouped digit
construction gives $B=O_\delta(i^{1+\delta})$ for each fixed
$\delta>0$. Iteration gives norm decay at most
$C'\exp(-c n/m^{2+2\delta})$ on every difference space up to m.
The finite primitive base has exponential decay on mean-zero
functions. Orthogonality gives the same estimate on their sum.
As in §23 the point-start cost is $O(3^m)$ and the bounded
endpoint reweighting replaces the stationary base by b. Take
$2\delta=\varepsilon$. The seed allowance is constant.

A statistic detecting slow convergence at growing widths is
membership of the observed positive slots in the projection of
the length-n joint survivors. Its conditional expectation is one,
whereas its uniform expectation is at most $C\sigma^n/9^m$ by
§25. Thus total variation tends to one when
$m\log 9-n\log\sigma\to+\infty$, even forgetting all base data.
This is a linear lower bound from support size. It leaves the
gap to the nearly cubic sufficient time open.

### 27. How much randomness reaches the slots?

The support estimate loses information every time the second
constant returns to zero. The two q choices then give identical
[sparse transitions](../cost33/realization.md#the-pair-action).
At a nonzero destination q is forced. Thus, given the five-unit
seed, the sequence of subsequent p's determines all the slots.
This is the [collapsed path count](../mid37/README.md) viewed
under the conditional sampling law.

Write $\pi_i=b_i r_i/(br)$ for the stationary base distribution
of §26, using a positive right eigenvector r. The stationary
frequency $f=\pi(z=0)$ satisfies
$$
 0.378095609\le f\le0.378095610.
$$
To check this with integers, multiply a row and a column of
$J^{200}$ entry by entry and normalize the products to sum to
one. The desired distribution is a convex combination of these
144 laws by expanding b and r as positive sums of rows and
columns, respectively. [The replay](joint37.py) bounds the
zero mass over all combinations. This frequency differs from the
endpoint mass in §25.

Fix $\eta>0$. Under joint survival, with probability tending to
one, at least $(f-\eta)(n-2)$ of the last $n-2$ destinations
have zero constant. This follows from the finite Markov chain
ergodic theorem and the bounded endpoint reweighting in §23.
Each such p sequence from a fixed seed accounts for at least
$2^{(f-\eta)(n-2)}$ distinct surviving words, all with identical
positive slots. Thus all but vanishing conditional mass lies
on at most
$$
 C\exp\{n(\log\sigma-(f-\eta)\log 2)\}
$$
slot lists. Under uniform sampling the mass of this set is at
most its cardinality divided by $9^m$. Letting $\eta$ be small
proves that the total variation distance tends to one whenever
$$
 \limsup n/m < \frac{\log9}{\log\sigma-f\log2}
 \simeq 5.32685
$$
as n and m grow. This improves the linear obstruction even
though it does not determine a mixing threshold.

### 28. Recovering both signed vectors in the survival law

Cycle 38 · base `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8` ·
[Forecast](forecast38.md) · [Exact counts](signed38.txt)

Keep the actual midpoint and offset vectors on joint survival.
Represent each nonzero vector uniquely by a sign times a member
of $\mathcal D=((1,0),(0,1),(1,1),(2,1))$. The offset direction
D never changes. There are exactly **four communicating classes**
at each fixed sparse width, one for each D. In the limit, given D,
the projective state has law b of §25, the two signs are independent
fair signs, and the positive sparse slots are uniform. These three
factors are independent. This holds for either first sign and the
growing widths of §26.

Here is the mixing law across classes. Entries are limiting probabilities
given joint survival, rounded to eight decimals.

| $\ell$ | $(1,0)$ | $(0,1)$ | $(1,1)$ | $(2,1)$ |
|---|---:|---:|---:|---:|
| 1 | 0.22698390 | 0.06068366 | 0.30553298 | 0.40679945 |
| 2 | 0.21379683 | 0.39374647 | 0.31207626 | 0.08038044 |

**Proof.** At fixed D use the 48 states consisting of the §25
state followed by the two signs in lexicographic order on
$\{1,2\}^2$. Count surviving letters by applying §22 to the
actual midpoint and multiplying the offset sign by $p(1+qz')$.
Each letter above a given edge permutes the four sign pairs.
The [integer replay](signed38.py) finds that the seventeenth
power of this matrix is strictly positive. Its Perron eigenvectors
are the lifts of r and b, with b divided equally among the four
sign pairs. This follows by summing first over the signs.

The §26 comparison now starts at $z=0$ with actual midpoint
$(1,0)$ and offset D. Each of the two slot controls fixes both
vectors, including their signs. Append a path of length 17 to
each desired signed endpoint instead of length 13. All fiber
permutations, the zero conditional mean at the last slot and
the telescoping estimate are unchanged except for constants.
This proves convergence from every signed starting point and
every sparse fiber. At fixed width the limiting law is positive
everywhere in this class, proving the asserted communication.

Let $c_{\ell,D}$ count the five-unit seeds on the twelve states
in direction D, summing over both signs. The exact weight at n
pairs is
$$
 \frac{c_{\ell,D}J^{n-2}\mathbf1}{c_\ell J^{n-2}\mathbf1}
 \longrightarrow \frac{c_{\ell,D}r}{c_\ell r}.
$$
The [transcript](signed38.txt) gives zero-based signed seed
indices with multiplicity and bounds each limiting ratio by
the extremes on columns of $J^{200}$, since r is a positive
combination of those columns. The signed counts are compared
to the unnormalized recurrence through seven pairs. From here
run `python3 -B signed38.py | diff -u signed38.txt -` with pipe
failure propagation.

### 29. Fluctuations at the entropy bound

A slow statistic can still detect nonuniformity **at** the
linear boundary of §27. Write $N=n-2$, $h=\log\sigma-f\log 2$
and let $Z_N$ count zero destinations among these N steps.
For a fixed real a, if
$$
 (Nh-m\log 9)/\sqrt N\longrightarrow a,
$$
then the limiting inferior of the total variation distance of
the positive slots from uniform is at least
$$
 1-\Phi\left(\frac{a}{\tau\log 2}\right)
$$
where $\Phi$ is the standard normal distribution function and
$\tau>0$ is defined below. In particular at the boundary with
bounded rounding error the distance stays at least one half
in the limit inferior. This is a necessary condition on mixing.
It leaves the growth order of the sufficient time open.

**Fluctuation proof.** Put $g(j)=1_{z(j)=0}$ and
$J(t)_{ij}=J_{ij}\exp(t g(j))$. Write $L(t)$ for the log of
its leading eigenvalue near zero. This eigenvalue is simple
by primitivity, so the characteristic polynomial gives an
analytic branch there. The remaining spectrum is separated
in modulus. For any of the nonempty seed rows c above, the
moment generating function conditional on survival is
$$
 \frac{cJ(t)^N\mathbf1}{cJ^N\mathbf1}
 =A(t)\exp(N(L(t)-L(0)))(1+O(\theta^N)),
$$
with $A(0)=1$, analytic A and $\theta<1$ uniformly near zero.
Indeed the leading spectral projection gives the prefactor
and the remaining powers are bounded by a contour strictly
inside the leading modulus. Differentiating gives $L'(0)=f$
by the left and right eigenvector formula. Set $\tau^2=L''(0)$.

To see strict positivity use the stationary chain P of §26 on
the twelve states. Its tilted matrix is similar to $J(t)/\sigma$,
so its limiting variance per step is also $L''(0)$ by the same
expansion. Solve $(I-P)u=Pg-f$ on mean-zero functions, possible
by primitivity. The edge increments
$g(j)-f+u(j)-u(i)$ have conditional mean zero and telescope
up to bounded endpoints. Their stationary mean square is
therefore the limiting variance per step. If zero, every cycle
would have mean f. In the indexing of [§25](joint37.txt),
$7,10,7$ never visits zero while $6,2,11,1,6$ does.
Thus $\tau>0$. Substituting $t=s/\sqrt N$ and centering at
$Nf$ gives the normal limit with variance $\tau^2$.

For any $\delta>0$, test membership of the slot list in the
image of paths with
$Z_N\ge Nf+(a/\log 2+\delta)\sqrt N$. Each qualifying path
contributes at least $2^{Z_N}$ words with the same slots by
§27, all qualifying. The uniform mass of this image is at most
$C\exp(-\delta\log(2)\sqrt N+o(\sqrt N))$. Its conditional
mass is at least the corresponding normal tail in the limit.
Let $\delta$ decrease to zero. The argument works inside
each fixed offset direction as well as for their mixture.

### 30. A sufficient time from shared controls

The [new construction](../mid38/README.md#adjacent-slots-and-length)
also sharpens the sufficient time in §§26 and 28. For any one
of the four classes, or their original mixture, it suffices that
$$
 m^3(1+\log\log(m+3))^2=o(n).
$$
Here the input is joint survival from a five-unit seed. The
limit is the signed product law of §28 with the stated class
weights for the mixture.

Indeed for slot s take just the two families assigned to s by
the dyadic construction. Freeze all their control digits except
the one assigned to s in each family. Vary that digit over the
three choices. The two changes agree with the baseline below s
and give independent translations at s, since the surrounding
words have identity constant matrix. These translations also
preserve the selected midpoint and both offset readings. The
cost of the two families, including the fixed 17-step path of
§28, is $B_s=O(s(1+\log\log(s+3)))$. For the finitely many
small slots use §26. The comparison on difference space s
contracts by a fixed amount after $O(B_s^2)$ steps. Taking
the largest bound through m and absorbing the point-start
factor $3^m$ gives the assertion. Only the cost per family is
used here. A proof of faster mixing from the number of digits
controlled by each family would need an additional estimate.

### 31. A single moving slot remembers an offset

Cycle 39 · base `b07326cf07698c62ecdac07ba757fba690ab5d31` ·
[Forecast](forecast39.md) · [Decoder controls](reverse39.md)

At n pairs write X,Y for the sparse arrays and $\alpha_0,\alpha_+$
for the two readings at first offset one. For **every** word from
five units on,
$$
 X_n=\ell(\alpha_+-\alpha_0),\qquad Y_n=0.
$$
The [seed replay](reverse39.py) checks all 32 five-unit words by
the degree-46 calculation. Both arrays have degree at most n.
Normalize the next letters as in §22 and write $P=p\ell$ for the
first, $z=\ell Y_0$, $w=z-P$, and e for the product of the normalized
second letter with w. The [pair action](../cost33/realization.md#the-pair-action)
gives $Y'_{n+1}=0$, $Y'_n=P X_n$ and
$X'_{n+1}=P(1+e)X_n$. The last multiplier also transports each
offset by §24. This proves the identity, including when the
multiplier vanishes.

On joint survival, e equals the indicator of $w\ne0$.
For $n\ge3$ this gives
$$
 Y_{n-1}=r(z)X_n,\qquad r(0)=1,\quad r(1)=r(2)=-1.
$$
Consequently even at width $m=n-1$ the single observable
$Y_m=0$ detects exactly the diagonal offset direction $(1,1)$.
Its limiting probability under joint survival is about 0.305533
or 0.312076 according to the first sign, by §28. This gives a
positive lower bound on distance from uniform using one trit.
Inside the diagonal class the trit is identically zero, and
outside it the two nonzero values become equiprobable. This
moving observation concerns the end of the array. It does not
give a single-trit obstruction at the entropy scale of §29.

**The adjacent first coefficient behaves differently.** Fix
a nondiagonal class. Set $D=X_{n-1}/X_n$ for $n\ge3$. Then
$$
 D'=D+\frac{1+e r(z)}{P(1+e)}
   =D+\begin{cases} z-w&zw=0,\\0&zw\ne0.\end{cases}
$$
This follows by taking the coefficient immediately below the
new top. Each surviving letter translates D. Adding this trit
to the 48 signed states gives a matrix with positive 29th power
by [finite multiplication](reverse39.txt). Its left Perron law
is the signed law times the uniform trit, by the permutation
argument of §28. Thus $X_{n-1}$ becomes uniform even conditional
on the terminal signed state in that class.

### 32. Reading recent digits from the opposite end

On the same nondiagonal domain use a fresh variable T and define
$$
 R=\frac{T^nY(T^{-1})}{T^nX(T^{-1})}.
$$
The denominator is a unit. Given the terminal constant z, the
ratio through degree $j+1$ determines the **last j normalized
first letters** for $1\le j\le n-3$. At each nonzero destination
it also determines the second letter by survival. At a zero
destination either second letter acts identically on the sparse
lists and both signed vectors.

Indeed for the step from n to $n+1$ the reversed matrix gives
$$
 R'=\frac{T(P+R)}{T+P(1+e)+eR}\pmod{T^n}.
$$
The two affine corrections in the forward step affect only
ordinary degrees zero and one, hence cannot interfere here.
Since $R=r(z)T+O(T^2)$, the coefficient of $T^2$ in $R'$
is $P(r(z)-1)$. A nonzero coefficient gives P directly. A
zero coefficient forces $z=0$, giving $P=-w$ from the known
destination. Read $z=w+P$ and undo the step by
$$
 R=\frac{(T+P(1+e))R'-TP}{T-eR'}.
$$
The denominator has order one since $1-e r(w)$ is a unit.
The inverse loses one degree. Induction gives the asserted
window. The [replay](reverse39.py) uses polynomial numerator
and denominator pairs, checking every legal suffix length
through seven pairs. Run `python3 -B reverse39.py | diff -u reverse39.txt -`
here with pipe failure propagation.

The cutoff is optimal for these ratio observations at sufficiently
large n for each j, even given the signed terminal state. In the
[§25 graph](joint37.txt), state 6 has predecessors 0 and 9
with distinct second constants, hence distinct first letters.
Each incoming edge permutes the four sign pairs. By §28 both
predecessors with the required signs occur at the same sufficiently
large length from a seed of the chosen direction. Land at the same
signed state 6. The two new ratios agree through degree one
and differ at degree two by the formula above. Append the same
$j-1$ surviving steps. At each step the difference of the two
fractional images equals the old difference times T times a unit,
since the determinant is $T(T+P)$. Thus the final ratios agree
through j and differ at $j+1$. This sharpness concerns ratios,
without separate access to the two reversed arrays.

### 33. One comparison on several slot differences

Take the two [rotation families](../mid38/README.md#moving-several-digits-together)
at one anchor. Let S be their assigned slots, with all unassigned
digits frozen. In the signed chain of §28 the comparison of §26
works **simultaneously** on the orthogonal sum of difference
spaces indexed by S. Its path length B is the cost of this pair
of families plus 17, regardless of the number of assigned slots.

For a fixed input, choose the assigned control digits independently
and uniformly. Fix the endpoint and the 17-step path to it. At
each $s\in S$, condition on the digits assigned below s. The
lower output slots are fixed. The two digits assigned to s give
a uniform slot pair by the independent H and K changes. Later
digits leave it fixed. The reserved suffix is invertible on this
pair at fixed lower slots. Thus every difference function at s
has mean zero under these controls. By linearity the endpoint
mean vanishes for their entire sum, without having to condition
on the other final slots. The proof of §26 now gives
$$
 \|f\|^2\le CB(\|f\|^2-\|P^B f\|^2)
$$
on this sum with the same absolute constant. This saves prescribed
letters relative to concatenating individual comparisons. It
does not multiply the spectral contraction by the size of S.
An individual difference is already an allowed test function,
and orthogonality alone gave the maximum of the individual
operator norms. A stronger time estimate needs additional input.

**Time consequence.** For slot s the [recursive rotations](../mid39/README.md#faster-rotation)
at an assigned anchor cost $O(s\,2^{L(s)})$ pairs, where
$L(s)=\log_2^*s$. The proof of §30 therefore gives a sufficient
condition $m^3 4^{L(m)}=o(n)$ for the signed limit. The improvement
comes from shortening the comparison paths. The lower bound for
this specific way of building rotations is not a lower bound on
mixing time.

### 34. Diagonal recovery after a bounded shift

Cycle 40 · base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41` ·
[Forecast](forecast40.md)

Condition on joint survival with $\alpha_0=\alpha_+\ne0$.
For every $n\ge6$ the degree d of X is $n-D$ with
$D\in\{1,2,4\}$. All three occur and the deficit never
changes thereafter. In particular just four positions below the
declared top suffice to locate the unit denominator.

**Entrance proof.** Normalize arrays and midpoint vector by
multiplying by $\ell$. Stop a path when
$d=\deg X>\deg Y$ and $d\ge1$. At the next step
$Y'_d=P X_d$ and $X'_{d+1}=P(1+e)X_d$, so the inequality
persists, D is fixed and the new adjacent ratio is $r(w)$.
Survival allows at least one continuation from each signed
state by §28.

Before stopping, both degrees are at most one. Here is the
complete transient calculation for each sign. A five-digit
entry lists $z,X_1,Y_1$ and the two normalized midpoint
coordinates. Multiplicities count words. The last column
counts new entrances only.

| n | Still outside | New entrances by deficit |
|---:|---|---|
| 2 | 20102 for sign 1 or 20110 for sign 2 | 3 at 1 |
| 3 | 2 × 02102 | 1 at 1 |
| 4 | 2 × 10222 | 2 at 2 |
| 5 | 4 × 01211 | none |
| 6 | none | 4 at 4 |

The first row uses the [five-unit seeds](../mid36/low.py).
For the next rows take both P and both normalized second
letters Q. Retain $e=Qw=[w\ne0]$ and nonzero midpoint.
Update midpoint as in §28 and compute
$$
 Y'_1=Y_1+P X_1,\quad X'_1=X_1+P-ew,\quad
 X'_2=P X_1+eY'_1 .
$$
There is no $Y'_2$. This exhausts the alternatives including
multiplicity two at zero destinations. In particular the
exceptional path cannot repeat indefinitely.

**Reading.** Reverse at d in place of n in §32. For
$1\le j\le d-3$ the terminal z and ratio through $j+1$
again determine the last j normalized first letters. Indeed
the entrance degree is at most two. The earliest predecessor
needed has degree at least three and hence already has the
adjacent ratio. Each inverse uses the same affine cutoff and
loses one coefficient. The [Lean comparison](../formal40/README.md)
verifies the local precision step. The [word replay](diagonal40.py)
counts through ten pairs and tests all eligible lengths through
seven. No sharpness for these shifted windows is needed here.

### 35. A single linear trit at the entropy boundary

Take the same diagonal conditioning. Write $F$ for the law
of the m positive pairs and $L$ for the largest distance from
uniform among their nonzero linear trits. Then
$$
 L\ge \frac{\|F-U\|_{\rm TV}}{\sqrt{9^m-1}} .
$$
Indeed each nontrivial Fourier coefficient is bounded by twice
the corresponding trit distance. Parseval and Cauchy–Schwarz
give $4\|F-U\|_{\rm TV}^2\le\sum_{a\ne0}|\widehat F(a)|^2$
using unnormalized Fourier sums. At the rounded time of §29
this gives a lower bound $(1/2-o(1))/\sqrt{9^m-1}$, too
small to prove a persistent bias.

For $N=n-2$ nearest to $5.32685m$, the [exact counts](trits40.txt)
give the following distances. Each entry lists full distance
followed by L.

| m | N | sign 1 | sign 2 |
|---:|---:|---|---|
| 1 | 5 | .198, .141 | .215, .132 |
| 2 | 11 | .242, .099 | .222, .096 |
| 3 | 16 | .285, .078 | .294, .068 |
| 4 | 21 | .296, .043 | .286, .037 |
| 5 | 27 | .262, .023 | .254, .024 |

The [enumeration](trits40.py) retains the 12 projective
states and both arrays, summing over terminal states. The
four signed lifts have identical projective transitions with
multiplicity. An integer ternary Fourier transform evaluates
every linear trit. The transcript gives sign, m, N, surviving
count, maximizing coefficients in interleaved X,Y order,
three counts by direct evaluation and both distances.
At every tested width a maximizer uses only the first pair.
That fixed observation tends to uniform by §30. Whether any
moving linear trit retains positive bias remains open.

Replay from here with Python 3.9+.

~~~sh
set -eo pipefail
python3 -B diagonal40.py | diff -u diagonal40.txt -
python3 -B trits40.py | diff -u trits40.txt -
~~~

### 36. Which shifted ratios are arithmetic?

Cycle 41 · base `b3fe23e78c8f54234afe098c09cd9bc56cbff045` ·
[Forecast](forecast41.md)

Fix either first sign, joint survival and the diagonal direction.
For each stable deficit D in §34 let $c_D$ count the six-pair
words on the 48 signed states of §28. For the signed adjacency
matrix A and any positive right Perron vector v, the limiting
conditional probability of D is
$$
 \frac{c_D v}{(c_1+c_2+c_4)v}.
$$

| First sign $\ell$ | D = 1 | D = 2 | D = 4 |
|---|---:|---:|---:|
| 1 | .801685501 | .093310704 | .105003793 |
| 2 | .817123438 | .086046865 | .096829696 |

Entries round down to nine places. Indeed counts at n pairs
are $c_D A^{n-6}\mathbf1$. Primitivity gives the limit. The
[integer enclosure](law41.py) uses ratios separately in each
column of $A^{800}$ and takes extrema, valid since multiplication
by v averages them with positive weights. [Counts](law41.txt)
agree with word expansion through ten pairs.

**Exact arithmetic image.** Fix D, a terminal signed state and
a desired ratio through degree $j+1$, $j\ge1$. For $n\ge j+23$
the following test is necessary and sufficient, independently
of D and the first sign.

1. Start in each of the 48 states at time $n-j$ with just
   $R=r(z)T\bmod T^2$.
2. Follow j edges of the signed graph to the specified state.
   For an edge from constant z to w use $P=z-w$ and the §32
   fractional transformation. Increase the precision by one
   at each edge.
3. Accept precisely the resulting ratios. Equivalently read
   the proposed ratio backwards, retaining possible predecessor
   states and checking the constant and slope at every step.

Indeed each $c_D$ is nonempty, and $A^{17}$ is positive, hence
all these starting states occur after the prescribed prefix
length. The degree then exceeds two. In the fractional step
the numerator has a factor T and the denominator is a unit,
so a ratio modulo $T^k$ determines the image modulo $T^{k+1}$.
The affine cutoff holds throughout since the input degree starts
at least three and increases by one. Every graph path appends
actual letters preserving the specified direction and deficit.
This proves sufficiency. Necessity follows from §34. The same
argument works from seven pairs if one restricts the starting
states to the actual support at the chosen time.

For fixed terminal state there are at most $2^j$ admissible
ratios among $3^j$ formal ones with the required head. The
last j first letters and terminal constant determine all the
successive constants and hence the ratio. Already at one step
over a signed lift of projective state 6 there are exactly two
choices, from states 0 and 9. Their two second coefficients
form a nonaffine subset of the ternary line. Thus a linear
head condition misses a genuine arithmetic restriction even
after arbitrary prefix length. This test concerns a reversed
ratio, without prescribing the two arrays separately.

**Sharpness.** Those two paths agree through degree one and
differ at degree two. Append the same $j-1$ legal edges to
both. The difference acquires exactly one power of T at each
step by the determinant calculation of §32. They have identical
terminal signed state and deficit and agree through j, yet
their earliest requested letter differs. Thus $j+1$ is sharp
in the worst case for each deficit. The [replay](image41.py)
compares reachable triples of deficit, signed state and ratio
against direct words at eight to ten pairs. The [second table](image41.txt)
counts distinct state-ratio pairs and the minimum and maximum
fiber sizes in the unrestricted starting graph through twelve
steps.

### 37. Moving linear tests with a fixed high part

At the rounded entropy time of §35 restrict the maximization to
trits involving the last observed pair. The [exact maxima](moving41.txt)
are smaller than the unrestricted maxima for every tested $m>1$.

| m | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Sign 1 | .141243 | .071886 | .038928 | .019175 | .006274 |
| Sign 2 | .131720 | .082433 | .044732 | .016262 | .005330 |

For a character with coefficients $(a_i,b_i)$ on normalized
positive slots, the affine pullback along a legal edge adds
phase exponent $a_1(P-ew)$ and replaces each pair by
$$
 (a_i+P b_i+P(1+e)a_{i+1},\ b_i+e a_{i+1}),
 \qquad a_{m+1}=0.
$$
This is the transpose of the §31 step with its constant term.
The highest active pair stays active. The [check](moving41.py)
compares this rule on zero and the basis for each maximizer,
and uses the §35 transform to test all coefficients.

**Uniform bound over prescribed high parts.** Fix any linear
reading B of pairs above k, possibly varying with n. Add a
uniformly sampled linear reading a of the first k pairs U.
For every $\eta>0$ the fraction of a for which the resulting
trit has distance at least $\eta$ from uniform is at most
$$
 \frac{4}{9\eta^2}\sum_u \Pr(U=u)^2 .
$$
Indeed, with $\omega$ a primitive cube root of unity, the mean
square of $\mathbb E\omega^{B+a(U)}$ over a is
$\sum_u|\mathbb E[1_{U=u}\omega^B]|^2$ by orthogonality.
Ternary total variation is the largest absolute atom deviation,
at most two thirds of that character modulus. This proves the
bound for any law. It is checked on every high part in the
finite tests.

For the diagonal law the collision sum is $O(9^{-k})$ when
$k^3 4^{L(k)}=o(n)$ with L as in §33. Indeed the comparison
there gives an L² error at most a constant times
$3^k\exp(-c n/(k^2 4^{L(k)}))$ on positive-slot differences
in the stationary chain. The same bound holds for densities
by the adjoint norm. Returning to uniform surviving histories
reweights by bounded endpoint factors on the finite base,
so the marginal density relative to uniform stays bounded in
L². This proves the assertion even at the entropy boundary
for m, taking for example $k=\lfloor n^{1/4}\rfloor<m$.
Thus for **each** prescribed moving high part almost every
low completion loses bias. The worst completion, including
the unmodified high reading, remains open.

Replay from this directory with Python 3.9+.

~~~sh
set -eo pipefail
python3 -B law41.py | diff -u law41.txt -
python3 -B image41.py | diff -u image41.txt -
python3 -B moving41.py | diff -u moving41.txt -
~~~

### 38. Counting arithmetic ratios by a minimal backward test

Cycle 42 · base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470` ·
[Forecast](forecast42.md) · [Conditional Lean theorem](../formal42/README.md)

Fix either sign, a diagonal deficit and one signed terminal
state. At $n\ge j+23$ let $C_j$ count the ratios in §36 through
degree $j+1$. Then
$$
 C_j=\Theta(\rho^j),\qquad
 1.534380442926<\rho<1.534380442927.
$$
This counts distinct measurements. Repeated edges and distinct
histories giving a common ratio contribute only once. In
particular the realizable fraction of the $3^j$ formal heads
decays like $(\rho/3)^j$ up to constant factors.

**Reduction to a language.** Read normalized first letters
from last to first. At fixed terminal constant each such
string gives at most one ratio by the forward rule of §36,
and distinct legal strings have distinct ratios by §32.
The arithmetic test is therefore to start at the terminal
singleton and repeatedly replace a subset by the union of
its predecessors with the requested letter. Accept precisely
nonempty subsets at the end. For a proposed ratio also check
its head and the inverse congruences at each step. The
minimality below concerns the language of decoded letters,
with selectable terminal state and all lengths. It does
not count the cost of extracting letters from coefficients.

[Subset closure and refinement](language42.py) give 97 subsets
including the empty one. Color by acceptance, then replace each
color by the triple of old color and colors of its two successors.
The numbers of colors are 2, 3, 7, 14, 22, 24, 25 and then
stable. After r refinements equality means agreement on every
test of length at most r by induction. Stability suffices for
all lengths. Every color is reached from some terminal singleton
(the empty set already occurs after one forbidden letter).
Thus 25 states including the rejecting state are necessary and
sufficient. The four signed lifts of each projective terminal
state have the same language.

**Recurrence.** Number colors as in [the table](language42.txt).
Row i lists its two successors u,v. Start with $c_0(i)=1$
except zero at color 12, and put
$$
 c_{j+1}(i)=c_j(u)+c_j(v).
$$
Read $C_j$ at the starting color 0 to 11. At length twelve
there are between 12 and 138 ratios depending on that color,
3052 state-ratio pairs summed over the 48 signed states.
The earlier direct enumeration agrees through twelve.

The first twelve colors form a cycle under letter one, with
exits into the sink or colors 13–24. Every starting color can
reach this latter block. Its adjacency matrix has positive
thirteenth power. Newton identities give its characteristic
polynomial
$$
 x^{12}-x^{10}-x^8-2x^7+x^6-2x^5-3x^4-3x-2.
$$
Its Perron root exceeds the cycle radius one. Applying
Perron–Frobenius to the block and summing over the possible
initial cycle lengths gives the stated growth. The replay bounds
the root by the extreme coordinate ratios of consecutive powers
249 and 250 on the ones column, using integer arithmetic.

### 39. Adding the first positive slot pair

For each sign and deficit, every signed state occurs with
**every** normalized first positive pair $(X_1,Y_1)$ from
31 pairs onward. Start with the actual degree-classified
six-pair support and propagate sets under all surviving labels.
The [finite check](language42.txt) reaches $48\cdot9=432$
states first at 23 pairs for deficit one and 31 for the other
two. This support persists since each state has an incoming
edge and each edge acts on the extra pair by the permutation
$$
 (a,b)\longmapsto(a+P-ew,b+Pa).
$$

Consequently at $n\ge j+31$ prescribing the terminal first
slot pair alone removes **no** ratio from §38. Given an
accepted signed path, invert its pair action to select a
realizable starting pair. If both endpoint pairs are prescribed,
there is exactly one compatible terminal pair per starting
pair and legal ratio. Indeed the ratio fixes the letters and
constants, so all witnessing paths act by the same permutation.
This is an exact extra compatibility condition independent
of hidden signs. Earlier times require actual starting support.

### 40. A bound for every later moving test at fixed width

[Forecast](envelope42.md) · [Counts](moving42.txt)

At a reference time, condition on joint survival in the diagonal
class and separately on each of the twelve projective endpoints
of positive mass. Let B be the maximum total variation from a
uniform trit over these conditional laws and every linear form
involving pair m. Then B bounds the same tests at **all later
times** at this width, even with a projective endpoint supplied.

Condition on the reference state and the subsequent edge labels.
Future survival and labels depend on the past only via that
state. The affine pullback of §37 preserves the highest active
pair, and its translation only permutes the trit values. Each
component therefore has distance at most B, and convexity
gives the bound for the mixture. The argument does not condition
on hidden endpoint signs.

At $m=6$, $N=n-2=32$, the worst unconditional distances are
about .00225 and .00228. For both signs all such distances
are **below .019 for every $n\ge34$**, including with the
projective endpoint given. The [integer transform](moving42.cpp)
retains endpoint histograms before summing, using the
[signed seed projection](seeds42.py). Columns are sign, m, N,
total, aggregate score, maximizing conditional score and that
state's count. Divide each score by three times its count as
in §35. The signed 64-bit transform is safe since there are
at most $4\cdot3^{32}$ paths and each coefficient is a
difference of disjoint counts. Fraction comparisons use 128 bits.
The [check](verify42.py) recovers all ten earlier maxima.
These fixed-width bounds leave uniform decay as m grows open.

Replay §§38–40 here with Python 3.9+ and C++17.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B language42.py | diff -u language42.txt -
c++ -O3 -std=c++17 moving42.cpp -o "$d/moving"
python3 -B seeds42.py | "$d/moving" | diff -u moving42.txt -
python3 -B verify42.py
~~~

### 41. How many histories give one ratio?

Cycle 43 · base `1b3f59581c2189e2aa73400ba966b4a021628b6a` ·
[Forecast](forecast43.md) · [Lean reachability](../formal43/README.md)

Fix the first sign, a diagonal deficit D, a terminal signed
state t and a suffix length j. Let $a=n-j$ be the prefix length
in pairs, at least seven. Count raw unit histories, with each
pair of offset readings attached to a single unit string.
Let $c_a(i)$ count surviving prefixes of deficit D at signed
state i, propagated from §36. Given a legal reversed ratio R,
let S be its final predecessor subset from §38 and Z the number
of zero destinations among its j steps. Its exact multiplicity is

$$
 m_a(R)=2^Z\sum_{i\in S}c_a(i).
$$

Indeed t and the ratio fix every normalized first letter and
all the constants. From each allowed predecessor the signed
path is deterministic. At nonzero destinations the second
letter is forced. At zero destinations either choice works,
with identical actions on all retained data. This proves the
formula, including rejection when the prefix mass is zero.
For the histogram, start at the singleton t and counter zero.
Add one to the counter whenever the **current** subset has
constant zero before moving backwards. Merge equal subset and
counter pairs by adding counts of strings. After j steps group
their counts by the displayed multiplicity.

**Exactly one exceptional string.** Among the 97 subsets there
are 48 singletons, 48 triples and the empty set. From a singleton
letter one always gives a singleton, while letter two either
fails or gives a triple. No triple returns to a singleton. Thus
only the all-ones first-letter string has a unique predecessor
state. This says nothing about uniqueness of its raw history.

Let $J_0$ count projective edges with duplicate choices at zero
removed. The number of distinct readings ending at a particular
signed lift of projective state t, for $a\ge23$, is exactly
$$
 C_j(t)=\frac{(\mathbf1^t J_0^j)_t+2}{3}.
$$
Each projective edge bijects the four signed lifts. Hence the
column sum counts signed paths to that lift, with one path for
the exceptional string and three per other string. This reduces
the counting recurrence to twelve states even though the
deterministic recognition problem needs 25.

[The multiplicity replay](fibers43.py) checks every signed
endpoint through twelve steps against §36 and compares raw
ratio histograms at ten pairs with seven-pair prefixes.
[The output](fibers43.txt) gives multiplicity and frequency
in the raw rows. At twelve steps after a 23-pair prefix it
reports state-ratio pairs, distinct multiplicities, minimum,
maximum and total word count for each sign and deficit.

### 42. Sampling histories versus sampling readings

In the same domain take $a\ge23$ and let j grow. Give each
projective edge into constant zero weight $2^s$, every other
edge weight one. Write $J_s$ for this matrix and
$P(s)=\log\rho(J_s)$. Thus $J_1$ is the path matrix of §25.
For every fixed real s the sum of $2^{sZ}$ over distinct
ratios equals the weighted column sum of §41 plus twice the
weight of the exceptional string, all divided by three. In
particular its exponential rate in natural logarithms is P(s).

Write p for the ratio law obtained by sampling the admissible
words uniformly. The positive normalized prefix masses are
bounded away from zero uniformly in a by primitivity and §36.
The total mass at t is comparable to $\sigma^j$ times the
prefix total, with $\sigma=\rho(J_1)$. Thus
$$
 \log p(R)=Z\log 2-jP(1)+O(1),\qquad
 \log\sum_R p(R)^s=j(P(s)-sP(1))+O_s(1).
$$
The first estimate uses the one-or-three bound and holds
uniformly over ratios. For the mean of Z under p use the
signed weighted transfer matrix with the normalized prefix row
and terminal column t. Its Perron root equals that of $J_s$ by
lifting the positive right eigenvector, and its support remains
primitive. The analytic projection argument of §29 gives
$\mathbb E_p Z=jP'(1)/\log 2+O(1)$, uniformly for these prefix
rows. This proves the entropy rates below, in nats per step.

| Law or statistic | Rate | Approximation |
|---|---|---:|
| Raw continuation count per unit prefix mass | $P(1)$ | .674557 |
| Uniform reading entropy | $P(0)$ | .428127 |
| Entropy of the induced ratio law | $P(1)-P'(1)$ | .412481 |
| Collision entropy of that law | $2P(1)-P(2)$ | .401001 |

**The two sampling laws separate.** The zero frequency Z/j
concentrates at .329074 for uniform readings and .378096 for
uniform histories (rounded). Indeed their exponential moments
at argument $u\log 2$ have log rates $P(u)-P(0)$ and
$P(1+u)-P(1)$ respectively. Analyticity and exponential Markov
bounds give exponentially small tails outside any fixed
neighborhood of the respective derivatives divided by log two.
The test $Z/j>0.35$ therefore separates the laws with exponentially
small errors. Total variation tends to one even though the
supports agree. The relative entropy per step of p against the
uniform reading law tends to about .015646.

[The enclosure](pressure43.py) uses integer powers for s zero,
one and two. As in §27, the stationary mass at zero is
$P'(s)/\log 2$. [Output](pressure43.txt) gives lower and upper
bounds scaled by $10^{11}$ for the Perron root and this mass,
followed by floating point logarithms for orientation.

### 43. Two additional low pairs

The first full prefix lengths for the 48 signed states together
with both trits in each of the first two positive slots are

| First sign | D = 1 | D = 2 | D = 4 |
|---|---:|---:|---:|
| 1 | 30 | 37 | 36 |
| 2 | 29 | 37 | 36 |

Use the [six-pair supports](law41.txt) with their actual low
slots retained. The [replay](fibers43.py) propagates all
surviving extensions until the set has $48\cdot81=3888$
elements. The preceding size is 3887 for deficits one and two,
3883 for four. Each edge permutes the low data by triangularity
and every base state has an incoming edge. Full coverage thus
persists, so these thresholds are exact for the complete product.

At or beyond the applicable prefix length any legal ratio can
coexist with any terminal low pair of slots. Invert the suffix
action on both slots, then choose the required prefix at a
predecessor in S. For exact counts replace $c_a(i)$ in §41 by
the count with that inverse low value. With both low endpoints
supplied one must also check the unique affine update. These
claims allow a fixed deficit and exact terminal signs.

Replay §§41–43 here with Python 3.9+.

~~~sh
set -eo pipefail
python3 -B fibers43.py | diff -u fibers43.txt -
python3 -B pressure43.py | diff -u pressure43.txt -
~~~

### 44. The graph of a reading

Cycle 44 · base `aa4beaabe64cc055009aa1544bc5db7357042913` ·
[Forecast](forecast44.md) · [Lean predecessor theorem](../formal44/README.md)

Use §41 with $a\ge7$. Let U and V be the normalized positive
slots 1 through m of both arrays at the cut a and the terminal
time $a+j$, respectively. Write $c_a(i,u)$ for the refined
prefix count. A legal ratio R through degree $j+1$ at t gives
one affine bijection $F_R$ of the $N=9^m$ low values. Exactly
$$
 2^{Z(R)}\,{\bf1}_{v=F_R(u)}\sum_{i\in S_R}c_a(i,u)
$$
raw histories realize $(R,u,v)$. Indeed §41 fixes the sequence
of constants and first letters. The update in §37 depends only
on these data, and the signed path exists from every member
of the predecessor set. In each slot the diagonal block is
a shear, so the full affine action is invertible. The [formal
result](../formal44/README.md) counts the potential starting
states. The refined prefix counts are arithmetic input.

**Sharp finite thresholds.** For three low pairs, simultaneous
coverage of every signed state and every u first occurs at
35, 41 and 42 prefix pairs for deficits 1, 2 and 4 respectively,
for either first sign. When prefix coverage is full, we can
instead fix both low values and ask if *some* ratio works for
each t. The first suffix lengths giving every triple $(u,v,t)$
are as follows.

| m | j | Missing triples at j−1 after forgetting both terminal signs |
|---:|---:|---:|
| 1 | 15 | 6 |
| 2 | 23 | 12 |
| 3 | 29 | 126 |

The [calculation](joint44.py) starts with every state and the
identity relation, then unions input masks at each output.
For each projective edge all four signed lifts at the source
cover the four destination lifts, checked directly. Once full,
coverage persists since each state has an incoming edge acting
by a permutation. The same argument applies to prefix coverage.
[Replay data](joint44.txt) include the previous prefix sizes
and a check of the formula at $a=7,j=3,m=3$ on all surviving
ten-pair diagonal words, decoding their actual ratios backwards.

### 45. Information gained from a second endpoint

Sample histories uniformly at fixed first sign, diagonal deficit
and terminal signed state. Put $b(m)=m^3 4^{L(m)}$ as in §33.
For $b(m)=o(a)$, **either endpoint separately** costs asymptotically
no ratio information, uniformly in j. In fact on the support of R,
$$
 \Pr(U=u\mid R)=\frac{1+o(1)}N,\qquad
 \Pr(V=v\mid R)=\frac{1+o(1)}N .
$$
These are relative estimates even for rare ratios. Given R, the
two endpoints together have entropy $\log N+o(1)$ in nats.

To see this, start the signed stationary transition of §§26–28
at any point over one base state. By §37 the density difference
from starting uniformly over its low fiber has L² norm at most
$C3^m\exp(-c k/(m^2 4^{L(m)}))$ after k steps. Each stationary
atom has mass at least a constant times $1/N$. Thus the difference
in density is bounded everywhere by
$C' N\exp(-c k/(m^2 4^{L(m)}))=o(1)$ when $b(m)=o(k)$.
For the uniform start on that fiber the final density depends
only on the base and converges uniformly to one by primitivity.
Fixing both base states makes all raw paths equiprobable by
telescoping the Perron weights. Consequently any such bridge
has terminal low probabilities $(1+o(1))/N$ from every low
start. Apply this from each six-pair seed for $k=a-6$, then
mix over starts and the predecessors in §44. The permutation
gives the second marginal and the conditional entropy.

If also $b(m)=o(j)$, the same bridge estimate on the suffix
gives $\Pr(V=v\mid U=u)=(1+o(1))/N$ uniformly, by mixing over
starting states conditional on u and arrival at t. Therefore
$$
 I(R;U,V)=\log N+o(1),\qquad
 H(R\mid U,V)=j(P(1)-P'(1))-m\log 9+O(1)
$$
by §42 and the entropy chain rule. In particular a ratio drawn
from its history law carries a specified u to a specified v
with probability $(1+o(1))/N$. Indeed conditioning on U changes
all ratio masses by factors $1+o(1)$. The entropy identity
averages over endpoint pairs. It does not assert equal sizes
of all individual ratio fibers or cover the uniform reading law.

Replay §§44–45 from here with Python 3.9+.

~~~sh
set -eo pipefail
python3 -B joint44.py | diff -u joint44.txt -
~~~

### 46. One input identifies the reading

Cycle 45 · base `0367447fe00c8e105fc1801ef653cbce8228963c` ·
[Forecast](forecast45.md) · [Lean action](../formal45/README.md)

Fix the terminal constant w and length $j\ge1$. On the legal
ratios of §44 the map $R\mapsto F_R(u_*)$ is injective already
at **width j**, where $u_*$ has $X_1=1$ and every other positive
trit zero. Thus one common input suffices even without observing
its image relative to the image of zero. Full prefix support
ensures the probe is available at each required signed state.
Without that hypothesis the assertion concerns evaluation of
the abstract action. The actual prefix of a measured history
need not equal this probe.

To prove it, pad the probe by zeros and propagate the positive
slots by the rule of §37. Before step d, for $1\le d\le j$,
X has exact degree d and Y has degree below d. After the step
$$
 Y'_d=P X_d,\qquad X'_{d+1}=P(1+e)X_d,\qquad e=[w\ne0].
$$
This proves the induction and restores the omitted final
$X_{j+1}$ from $Y_j$ and w. For $d\ge2$ compute
$$
 c=\frac{Y'_{d-1}X'_{d+1}-Y'_d X'_d}{(X'_{d+1})^2}
   =P(r(z)-1),\qquad z=w+P.
$$
Indeed $Y_{d-1}=r(z)X_d$ by the preceding step, and
$X'_d=X_d+P X_{d-1}+eY'_{d-1}$. Thus $P=c$ if nonzero
and $P=-w$ otherwise. Undo the affine step in ascending
order and continue with destination z. At d one simply read
$P=Y'_1$. Now §36 gives the unique ratio through degree j+1.
[Reverse45](../formal45/README.md) formalizes the forward
implication from equal stable ratios to equal affine actions.
This converse on the chosen input is a research proof.

**A bad probe stays bad.** From the all-zero positive input,
strings 11 and 22 ending at w one give the same positive output
$(X_1,Y_1)=(2,2)$, $(X_2,Y_2)=(1,0)$ and zeros above.
They are legal at the same terminal state with midpoint (1,1)
and offset scalar one. Their starting constants are zero and
two. Append any common surviving continuation. Equal probes
remain equal while the ratios differ by §38. Thus for every
$j\ge2$ zero can fail even if all positive slots are supplied.
For any separating single input, counting outputs gives
$m\ge jP(0)/\log 9-O(1)$ by §38 at a fixed terminal state.
The linear order of the sufficient width is therefore necessary.

[Finite replay](action45.py) checks all legal strings at one
lift per projective endpoint through length fourteen. The other
lifts have identical languages by §38. [Columns](action45.txt)
are length, total strings with endpoint, and the first common
separating widths for zero, the specified probe, and all three
inputs zero and the two first-slot basis vectors. Zero in a
width column denotes failure even through j+1, where these
outputs end. At fourteen the latter two widths are both eight.
These minima compare specified experiments only.

### 47. Uniform readings in a prescribed endpoint fiber

Let $C_j(t)$ count legal readings at the signed endpoint t with
unrestricted starting support. Assume $m^3 4^{L(m)}=o(j)$.
For **every** pair of low values u,v, uniformly,
$$
 \#\{R:F_R(u)=v\}=(1+o(1))C_j(t)/9^m .
$$
In particular the entropy of a uniform choice among these
readings is $\log C_j(t)-m\log9+o(1)$, for each pair separately.
For the arithmetic interpretation assume full prefix support
at width m, for instance by the prefix estimate in §45.
This experiment weights distinct readings equally.

To prove the estimate, count paths on the signed graph with
coincident choices at zero destinations identified. Its base
matrix has the same primitive support and projects to $J_0$.
The low mixing proof of §§26–33 applies with these weights.
Indeed every comparison path still exists, each specified step
has stationary conditional probability bounded below by a fixed
positive constant, and the stationary base masses are bounded
below on the finite graph. The alternatives used to translate
a slot still act by the same permutations, so any identified
paths have identical action. In particular distinct translations
cannot coalesce. The path comparison uses these bounds and the
length of the controls, with no factor exponential in their
length. Thus §45 gives relative error $o(1)$ from every u to
every v on each signed bridge of length j. Sum the path counts
over starting states. Each reading has three paths except the
all-ones reading, which has one by §41 and Reverse44. Restoring
that exception changes either count after division by three by
at most one. This is negligible since $C_j(t)/9^m$ grows
exponentially by §38. This argument does not estimate individual
raw-history entropies conditioned on rare endpoint pairs.

Replay from here with Python 3.9+.

~~~sh
set -eo pipefail
python3 -B action45.py | diff -u action45.txt -
~~~

### 48. A lower bound even with every probe

Cycle 46 · base `f8682965edac8ab642cac62745936e7a855e812f` ·
[Forecast](forecast46.md) · [S1 conventions](../synthesis/README.md)

For length j supply the signed terminal state and consider all legal
readings of §36 with unrestricted starting support. Let $a_j$ be
the least positive width separating the readings at every terminal
by their **entire affine actions**. Let $b_j$ require one common
input chosen before the terminal is supplied. The observations are
in normalized word coordinates. Then for every $n=3^r$, $r\ge0$,
$$
 j=2n+4\quad\Longrightarrow\quad j-4\le a_j\le b_j\le j.
$$
Thus both widths divided by j have limsup one. In particular no
fixed proportional saving works uniformly, even with adaptive
access to the low action. For every $j\ge6$, using the largest such
n with $2n+4\le j$ also gives $a_j>(j-4)/3$ by appending the same
surviving continuation. This leaves open the liminf and the best
additive saving.

**Two loops.** At projective state $(1,[2:1])$ the normalized
labels 21 return to that state. The bridge 1121 goes from there
to $(2,[1:1])$, where 12 returns. These assertions follow from
the signed edges of §28. Each fixed path permutes the four lifts
between its two endpoints. Consequently
$$
 (21)^n\,1121,\qquad 1121\,(12)^n
$$
can terminate at the very same signed state. The ratios are
different by §32. In fact the lifts can also start together,
since the two loops both fix the midpoint vector and negate
the offset scalar.

Write u for the **slot variable**, and encode positive-slot
columns starting at degree one. The two loops have no affine
translation because the first letter equals the destination
constant at each step. Their matrices are $I+D_+$ and $I+D_-$,
respectively. Multiplying the two shears of §37 gives
$$
 D_+=u\binom{-1-u}{1}(1,1),\qquad
 D_-=u\binom{1-u}{1}(1,-1).
$$
Each satisfies $D^2=-u^2D$. Thus in characteristic three
$(I+D)^n=I+u^{2n-2}D$ for odd powers of three, including one.
Both loops therefore fix **every** input through slot $2n-1$.
Since the intervening bridge acts by the same affine map, the
two experiments agree to that width.

The [Lean proof](../formal47/README.md) verifies both signed paths and this equality for all common probes.

The first difference is exact. Put $M_\pm=[u]D_\pm$ and
$L=\left(\begin{smallmatrix}1&0\\2&1\end{smallmatrix}\right)$.
At slot one the bridge sends v to $Lv+(1,0)^t$ by the first-slot
update. Since $M_-L=LM_+$, subtracting the first experiment
from the second at slot $2n$ gives $M_-(1,0)^t=(1,1)^t$
independently of the input. The [basis check](loop46.py)
tests this through $n=27$ on the signed graph.
The upper bound is [§46](#46-one-input-identifies-the-reading), now [verified on signed paths](../formal46/README.md).

### 49. Optimizing the input and realizing it

The [finite search](probe46.py) gives these first separating widths.

| j | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Entire action | 1 | 1 | 1 | 1 | 2 | 3 | 3 | 3 | 3 | 6 | 6 | 7 |
| One common input | 1 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 6 | 6 | 7 |

Subtracting the zero output isolates the linear part, a matrix of
polynomials in the slot variable acting by multiplication modulo
$u^{m+1}$. The two degree-one coordinate inputs therefore determine
it on the whole positive module by shifts. Together with zero they
give an exact test for equality of actions. Starting at this lower
bound, try common inputs in base-nine order with digit $X_i+3Y_i$
and slot one least significant. For widths above three the §46
input already attains the lower bound in this table. At j nine,
$(X_1,Y_1)=(1,2)$ with zero higher slots succeeds at width three,
while §46's fixed input needs four. One signed lift per projective
terminal suffices by §38.

**Arithmetic access.** Testing the action at a chosen input assumes
that input is available. For the §46 probe and widths 1, 2, 3
respectively, simultaneous availability at all 48 signed starting
states for both first signs and all three deficits holds at every
prefix length from **31, 33, 39** pairs onwards. These uniform
thresholds are sharp. They concern separate histories for the
requested states. For comparison the first full coverage of *all*
inputs across the same classes is at 31, 37, 42 pairs.

The [output](probe46.txt) gives length, action width, one-input
width and input code, then width, sign, deficit, first success,
permanent success and full coverage. The distinction matters.
At width one, sign one and deficit one the probe succeeds at 20,
fails at 21 and succeeds from 22. Propagate the six-pair supports
of §36 with their actual normalized slots until full coverage,
which persists by incoming bijections. Checking each intervening
length proves the thresholds. No monotonicity of probe access
before full coverage was assumed.

Replay from here with Python 3.9+.

~~~sh
set -eo pipefail
python3 -B loop46.py | diff -u loop46.txt -
python3 -B probe46.py | diff -u probe46.txt -
~~~

### 50. Exact width for a moving bridge

Cycle 47 · base 02c0e2987b8cc39ab805d637f542d2e7919d08d1 ·
[Forecast](forecast47.md) · [Signed graph test](split47.py)

Fix $N\ge1$. In §48 put the bridge at any one of $N+1$ positions
$$
 W_a=(21)^a\,1121\,(12)^{N-a},\qquad 0\le a\le N .
$$
The same signed endpoints are available throughout. Each loop
negates the offset scalar, which commutes with the bridge's scalar
multiplier, and fixes its midpoint vector. For $a>b$ write
$a-b=dt$ with $d=3^{v_3(a-b)}$. **On every common input**, the
first difference $W_b-W_a$ of the outputs occurs at slot $2d$
and equals $t(1,1)^t$ there (column notation).

Indeed remove the shared prefix, replacing the input by its image.
Each loop power of length d in loops has matrix $I+u^{2d-2}D_\pm$
by §48. Raising this matrix to t multiplies its first nonconstant
coefficient by t since $2d-1>0$. The bridge computation in §48
therefore gives precisely the displayed difference. Reattaching
the common suffix preserves that coefficient because the loop
matrix has identity constant term.

Let P be the smallest power of three with $2P>m$. At width m
equality is exactly congruence of positions modulo P. Consequently
there are $\min(N+1,P)$ observable classes. The minimum width for
this family is $2\cdot3^{\lfloor\log_3 N\rfloor}$ even with only
one probe. This proves the forecast and gives liminf **one third**
and limsup **one** relative to $2N+4$, by taking N just below
and at powers of three. The [replay](split47.txt) lists N, number
of positions and width. Resolving the full liminf requires either
other families of collisions or upper bounds for all legal paths.

### 51. A second probe saves one slot at length twenty

Supply the terminal as in §48 and choose probes uniformly across
terminals. The [enumeration](width47.txt) gives the following
exact widths. The last column lists all optimal probes supported
in slot one, encoded by $X_1+3Y_1$.

| j | Entire action | One input | Slot-one codes attaining action width |
|---:|---:|---:|---|
| 13 | 7 | 7 | 2,4,5,6,7 |
| 14–16 | 8 | 8 | 1,2,4,5,6 |
| 17 | 8 | 8 | 1,2,4,5 |
| 18 | 8 | 8 | 1,4 |
| 19 | 8 | 8 | 4 |
| 20 | 8 | 9 | none |

Thus the forecast for code 1 fails already at 13. At 20 the
two probes **zero and code 1** together attain eight. A single
probe with only $X_3=1$ nonzero attains nine.

**Certificate for the single-input lower bound.** At width m
write an action as $v\mapsto c+Lv$ in the slot variable. Two
actions agreeing on a probe with only its first r slots supplied
(and zeros thereafter) agree on every completion exactly when
their matrices agree modulo $u^{m-r}$. Indeed a change starts at
$u^{r+1}$ and we discard $u^{m+1}$. For necessity use each of
the two coordinate changes at the first free slot. For $r=m$
the condition is vacuous.

[The program](width47.py) enumerates backwards from one lift per
projective terminal as in §49. The three evaluations there give
both the full-action test and the matrix columns by subtraction.
Within each terminal group, collect actions agreeing in translation
and both columns through the first $m-r$ slots of their evaluations.
A collision on the zero completion within such a group eliminates
all completions. At $m=8$ all **81** two-slot prefixes are
eliminated this way. The pair witnessing failure can depend on
the prefix. No single fixed pair of actions is identical at eight.
The possible heads in the transcript refer only to this local
test. At nine the search continues to a full separating input.

These are algebraic experiments on the stable domain. Realizing
their probes on actual paths at a specified prefix length remains
a separate constraint. Run both checks in this directory.

~~~sh
set -eo pipefail
python3 -B split47.py | diff -u split47.txt -
python3 -B width47.py | diff -u width47.txt -
~~~
