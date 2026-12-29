# Synthetic Cohomology of Witt Carries IV

## Dual Measurements, Cartier Pairings and Arithmetic Transport

Research draft · [Series](README.md) · [Conventions](../synthesis/README.md#1-shared-conventions)

**Abstract.** At finite precision we represent every linear reading
of the cube quotient by a unique polar differential killed by
Cartier. We compute the adjoints of precision loss, substitution
and successive carries. The graph obstruction of Paper III instead
allows every polar functional, with a prescribed reading on the
root. We determine which scalar tests survive reparametrization
and explain the preprocessing needed for a sharp seven-output
arithmetic measurement. We compare a single graded residue with
the additional readings required for next-orbit prediction.
Exact scalar frequencies exclude every nonzero direction of three
candidate spaces from any common five-trit solution.

In §§1–4 C denotes Cartier, written $\mathcal C$ in the series.
A polar reading acts on an absolute jet before any stripping.

## 1. Representing readings

Write $J_N=k[[t]]/(t^N)$, $N\ge1$, and
$P_N=t^{-N}k[[t]]dt/k[[t]]dt$. The latter retains principal parts
with pole order at most N. Put $e_i=t^{-i-1}dt$ for $0\le i<N$.
Then
$$
 \langle v,\omega\rangle=\operatorname{Res}(v\omega),
 \qquad \langle t^j,e_i\rangle=\delta_{ij}.
$$
Changing v by order N or changing the differential by a regular one
adds a regular product. The displayed basis proves perfectness.
For $q=\lceil N/3\rceil$, $F:J_q\to J_N$ cubes a representative.
Its transpose is
$$
 C:P_N\to P_q,\qquad (Cb)_j=b_{3j}.
$$
Indeed $F(t^j)=t^{3j}$. This is the polar part of Cartier, which
retains exponents $3a+2$ and sends them to a (coefficient cube roots
are trivial here). Thus for $H_N=J_N/FJ_q$ we have
$$
 0\to H_N^\vee=\ker C\to P_N\xrightarrow C P_q\to0,
 \qquad H_N^\vee=\bigoplus_{3\nmid i,\ 0\le i<N}k e_i.
$$
Surjectivity follows from $e_{3j}\mapsto e_j$. Equivalently these
are exact polar differentials, since $d(t^{-i})=-i e_i$ and a
derivative has no surviving Cartier term. Cubing on $J_N$ factors
through $J_q$, so its endomorphism transpose appends zeros after C.
On the quotient itself cubing is zero. The annihilator of the
graph $(v,-Fv)$ in $J_q\oplus J_N$ consists of $(C\eta,\eta)$ by
evaluation on every v.

For $m\le N$ the transpose of forgetting is inclusion $P_m\subset P_N$,
by testing monomials. It restricts to the Cartier kernels, and C
commutes with these inclusions at the corresponding rounded lengths.
The annihilator of the truncation kernel on H is precisely the
included dual. In particular the dual of a tail
$U_d=\ker(H_N\to H_d)$ is a **quotient** by lower readings
(take $H_0=0$). Compatible continuous readings on the inverse limit
with discrete target k factor through a finite cut, since their
kernel is open. Hence the continuous dual is the union of these
finite polar kernels.

## 2. Moving both entries and fixing a reading

Let $f=\epsilon t+O(t^2)$ with $\epsilon=\pm1$. On functions use
$S_f v=v(f)$, on differentials $D_f(b\,dt)=b(f)f'dt$.
Orders and regularity are preserved. For any Laurent monomial
$\operatorname{Res}(f^a f'dt)=[a=-1]$. To include wild changes,
lift the coefficients to integers with leading coefficient ±1.
In characteristic zero the case $a\ne-1$ follows by differentiating
$f^{a+1}/(a+1)$, and $f'/f$ has residue one. The original product
has integral Laurent coefficients, so reduce its residue modulo three.
Only finitely many terms can contribute. This proves
$$
 \langle S_f v,D_f\omega\rangle=\langle v,\omega\rangle,
 \qquad S_f^\vee=D_{f^{-1}} .
$$
Since substitution commutes with cubing, transposition also proves
$CD_f=D_f C$ with the indicated precisions. Dependence on the lift
of a parameter jet disappears by perfectness. In particular $D_f$
acts on the annihilator. At $N=3$, $f=t+t^2$, $S_f^\vee e_2=e_2+e_1$
but $D_f e_2=e_2-e_1$. This first possible mixing already disproves
using forward pullback for the transpose. At smaller N only the
constant and linear slots can occur and the signs are self-inverse.

Suppose $U_d\ne0$ and i is its least noncube index. On this tail
$e_i(S_f v)=\epsilon^i e_i(v)$ because lower cube terms stay cubes.
Conversely for any higher noncube j use $f=t+t^{j-i+1}$.
Then $S_f(t^i)-t^i$ begins with $i t^j$. Descending induction in j
forces every tangent-fixed functional to vanish on all these higher
monomials. This proves the classification, including the full sign
test. For $N\ge2$ the whole space starts at 1. For $N=1$ it is zero.
With any earlier noncube slot k allowed, $t^k$ and its substitution
by $t+t^{i-k+1}$ already disprove invariance of the i reading.
On individual classes the first degree and nonvanishing are intrinsic,
even when its value changes sign.

## 3. The residual keeps cube positions

Use [Paper II §2](../synthetic2/README.md#2-the-difference-between-transports)
with $q=\lceil w/3\rceil$, $1\le w\le81$, $V=J_q$.
The linked word identity gives $-D^3$ on parent differences, the
formal comparison gives $-uD$. Thus $R_u=uI-F$ here uses endomorphism
cubing. Its transpose on $P_q$ is
$$
 (R_u^\vee b)_i=u b_i-b_{3i},\qquad b_j=0\quad(j\ge q).
$$

| u | kernel of R | image of R | kernel of transpose = image annihilator | image of transpose = kernel annihilator |
|---|---|---|---|---|
| +1 | constants | $tV$ | $k e_0$ | $b_0=0$ |
| −1 | zero | V | zero | $P_q$ |

The constant diagonal is $u-1$ and the positive block is triangular
with diagonal u, proving every entry even at $q=1$. The plus dual
sequence inserts $e_0$, applies the transpose, then reads $b_0$.
Forgetting dualizes to inclusion as above. In offsets the primal
action is $\epsilon S_f$, since $(f/t)^d=\epsilon\bmod t^q$ for
$d=405,1215$ by the 81st power. The simultaneous dual action is
$\epsilon D_f$ and the transpose is $\epsilon D_{f^{-1}}$.
The twists cancel in evaluation and commute with the residual.
Already at $q=1$, $f=-t$, the ordinary action would fix constants
while the offset action negates them. See [Lift27](../formal27/README.md)
for the forward results. Exactness supplies no arithmetic pair.

## 4. Carry in reverse

Use [Paper I §2](../synthetic/README.md#2-a-category-of-measurements).
With $M=3^j$, $j\ge2$, set $D=10M$, $z=\beta-a$,
$\lambda=ax(1+bz)$ for the appended units $(a,b)$.
For $T(v)=\lambda t^D v$ from $H_N$ to $H_{N+D}$,
$$
 T^\vee b=(\lambda b_{D+i})_{0\le i<N,\ 3\nmid i}.
$$
This is polar multiplication by $\lambda t^D$ modulo regular forms.
On the ambient complex the same rule uses all indices and shift
$D/3$ in degree zero. Reading index $D+3i$ proves the Cartier square.
The low target readings disappear and any discarded high source
readings are zero-filled by dual truncation. Thus all cut squares
commute. For nonzero multiplier the transpose is onto with kernel
$H_D^\vee$ included from below. For zero it vanishes. These are
basis statements dual to [Cohom20](../formal20/README.md).

A second pair $(c,d)$ has $\mu=cx(1+d(z-c))$. Applying its transpose
first and then the first transpose reads $\lambda\mu b_{40M+i}$.
The [word law](../formal15/README.md) identifies these evaluations
with actual child readings for initial zeros, five units and further
unit pairs at the specified scales. Indeed $N\le17M/3-1$ implies
$N+10M\le17M-1$, as required at $3M$. The raw response recursion
is nonlinear. Only the labelled class map has been transposed.

For the relative equation of [Paper I §4](../synthetic/README.md#4-transport-of-the-precision-sequence)
restrict the shift to the tail beginning at $5M$. Its transpose
therefore uses readings modulo lower ones. For independently supplied
right sides the two errors $E'-TE$ and $(g'_0)^2-T(g_0^2)$ are
evaluated separately on the ambient quotient. For either quantity Q,
$\Delta_{21}Q=\Delta_2 Q+T_2\Delta_1 Q$ by cancellation, so a final
probe evaluates the second error directly and the first via
$T_2^\vee$. Compatible genuine data kill both classes by the word
law and solvability. These errors do not modify the linear adjoint.

### Sharp domain of parameter commutation

For $\lambda\ne0$ the largest subspace where $S_fT=TS_f$ for every f
is $U_{\max(0,N-M)}$. In fact the defect is represented by
$\lambda(f^{10M}-t^{10M})v(f)$. Remove all cube terms in v.
The factor in parentheses has order at least $11M$ by Frobenius
and evenness. For $f=t+t^2$ its coefficient there is $10=1$ in k.
If v has visibility $i<N-M$ the leading error at $11M+i$ survives
the quotient. For example $M=9,N=11,v=t,\lambda=1$ fails at 100,
the first possible precision for this M. The actual tail beginning
at $5M-1$ is safe throughout the word window.

Dually, on all source classes the commuting probes are exactly those
supported below $11M$ (intersect with the available indices).
Indeed the same tangent substitution gives triangular defects with
every noncube leading index above $11M$. They span that tail.
On the safe source tail **all** probes commute after restriction
of the resulting readings to that tail. This distinction prevents
a parameter-dependent representative from being mistaken for an
invariant scalar.

## 5. What the words detect

[Integer ghost replay](../duality/words.py) uses the chapter's [reader](../arcs/check.py)
through degree 3697 inclusive, independently of the transport recursion.
At M = 81, test exclusive N = 404, 405, 406, 455, 456, 457, 458,
then N + 810 and N + 3240. Every target noncube basis reading
is compared with the successive and composite predictions.
Here are the first (degree, trit) pairs at the widest cuts.
A dash means no visible term in that window.

| Source | Pairs | Source | Intermediate | Final |
|---|---|---|---|---|
| 111212211 | 22, 11 | (404,2) | (1214,1) | (3644,1) |
| 111212211 | 21, 11 | (404,2) | — | — |
| 211112122 or 0211112122 | 11, 21 | (406,2) | (1216,1) | — |
| same two | 11, 22 | (406,2) | (1216,1) | (3646,1) |

In the first two rows $x=2$, $\beta=1$, $a=2$, $z=2$.
Given this prefix, the child digit equals z exactly when the
1214 probe is nonzero. The first multiplier is 2 or 0 and the
second is 1. At precision 1214 the two child classes still agree,
at 1215 they separate. Degree 1214 is even and earlier noncube
coefficients vanish. Without that hypothesis a term at 1213
can feed 1214 under $t+t^2$. This is a conditional witness,
not a uniform digit decoder for arbitrary prefixes.

### Both C18.97 corrections

Reconstruct the [boundary predictions](../formal20/README.md#separate-finite-check-of-the-cycle-19-boundary)
for each of the last two source words. Take p = A below 488,
q = B below 650, zero-extend and put $y=q-p^2$. After 11 the
actual rows minus $p^3+p^4+p^5-y^2$ below 974 and $y^3+y^4$
below 1460 are respectively zero and $t^{1458}$ for **each**
word. Thus the ambient B error pairs with a probe as $b_{1458}$.
Cartier sends $e_{1458}$ to $e_{486}$, excluding that detector
from the quotient dual. The A comparison suffices for the square
below 1460 because both A rows start at 486. Hence even the
discrepancy correction there is a cube.

The two-step leading comparison reaches at most 1268 in the middle,
or 1376 with a fresh second start. Neither includes 1458.
Consequently the checks at 1460 are separate finite evidence.
Inserting a new linear term in the transpose would be unjustified.
In particular this does not settle reappearance in nonlinear
products outside the window.

## 6. The dual graph and a test on actual histories

For $q=\lceil N/3\rceil$ the graph in [Paper III](III.md) has
boundary $(u,-Fu)$. Its dual functional $(a,b)$ descends exactly
when $a=Cb$, by perfectness. Evaluation on $(E,V)$ therefore
equals the residue of $(V+FE)b$. Forgetting the root restricts
b to the Cartier kernel. In particular, for the four thirteen-unit
parents the first graph degree is 10962. Reading it directly uses
$e_{10962}$, killed by the fourth Cartier iterate and by no earlier
iterate. The arithmetic family can still recover this trit from
other projected observations, as [D6](../duality/orbit6/README.md)
proves. Ambient linear descent and recovery on a subset differ.

The [truncated group law](../duality/formal11/README.md) and
[absolute-window kernel](../duality/formal12/README.md) locate the
parameter symmetries used in normalization. On the four parents,
[D10](../duality/review10/README.md) gives independently sharp
absolute exclusive cuts 2915 and 4859 for projected A and B.
Normalize the two jets together and use B slot 135 to orient
the resulting vector. This step costs access to the input jets.

## 7. Optimal output count after normalization

**Seven is the minimum number of trits** for the 1,024 oriented
[D11](../duality/review11/README.md) classes. Six trits have only 729
possible values. The following fixed linear maps attain seven, or
save input slots at the cost of one more output.

| Coefficients | Output trits | Slots in forms | Slots including orientation | Nonzero coefficients |
|---|---:|---:|---:|---:|
| [forms7.txt](../duality/review12/forms7.txt) | 7 | 70 | 71 | 161 |
| [forms8.txt](../duality/review12/forms8.txt) | 8 | 26 | 27 | 55 |

The eight-output witness improves D11's 113 slots in the forms.
Neither support size is claimed minimal. For comparison, D11 attains
ten outputs from ten slots by using coordinate readings and taking
the sign orbit of their tuple.

The [D12 witness and replay](../duality/review12/README.md) verify
separation. The lower bound counts arbitrary ternary outputs.
The upper bound uses fixed linear forms **after** orientation.
It implies neither an invariant linear map on unnormalized jets
nor optimal input support. See [D1 replay](../duality/README.md#replay-and-scope)
for the underlying finite tests. A determinant construction and
global duality outside these windows remain open.

### Recovering orientation from the support

The [D13 seven-output map](../duality/review13/seven.txt) reduces
the support to **65** slots of normalized B. It uses ten odd slots
already in that support to determine the orientation. Their tuples
on the chosen representatives form a set of size 412 disjoint from
its negative. Membership decides whether to negate the odd slots
before applying the seven forms. This lookup is nonlinear. Without
it the same matrix gives only 1,586 codes on 2,048 signed rows and
changes every code upon reversal. Hence some different classes
collide. Whether seven linear readings alone admit a decoder for
both signs remains open.

An alternative on **24** slots has no orientation step. Write X
for the tangent-normalized B vector starting at absolute degree
4184. Take the [seven even forms](../duality/review13/even.txt)
and append the bit
$$
 (X_{659}-X_{671})^2.
$$
The even forms have 894 joint values. Reversal fixes these and
negates the last difference. Squaring it resolves every remaining
tie on either orientation. An invariant linear form on the entire
vector space can use only even positions, since each odd coordinate
changes sign. Even the complete even part has just 1,012 values
on this table. The final quadratic therefore does essential work.

The [finite checks](../duality/review13/README.md) also distinguish
coordinate selection from linear compression. The particular ten
slots of D11 realize all $3^{10}$ ordered differences on oriented
rows. Every rank-deficient linear map on those slots kills a
realized nonzero difference. This argument leaves other ten-slot
supports open.

## 8. One parent trit and a 242-way prediction problem

Use the four words with arbitrary initial zeros from
[Paper V §2](V.md#2-a-common-arithmetic-example). Both tasks start
on the same domain. Their input conventions determine which dual
readings can be compared.

**Recovering the graded trit.** With $x=s$ we have
$\tau=xsH_{10962}$. The direct reading in §6 uses a cube slot.
For projected E and H in a common parameter, set
$$
 i=3698,\quad j=11474,\quad U=2t^{-i}[E],\quad
 R=[H]+t^{7290}[E].
$$
At relative cut 1413 from degrees 2916 and 10206,
[D6](../duality/orbit6/README.md#the-trit-residue) gives
$$
 \tau=1+2[t^{144}]\,t^{1-j}R' U^{143}.
$$
This is one output trit after preprocessing. The measured pair
suffices without the labels, although constructing the pair from a
word uses s. The shift commutes with substitution through the cut,
and normalization fixes the indicated residual coefficient even
under reversal. The first two suffixes at zero initial zeros
coincide after normalization one slot earlier. Thus the cut is
sharp. The formula does not put the original cube-slot functional
in the annihilator of cubes.

**Predicting the next orbit.** Supply the labeled parent orbit at
relative cut 1458. On a fixed suffix with at least 14 initial zeros
the trit and the whole supplied orbit are constant, yet there are
242 distinct next-orbit answers. Four additional trits cannot
separate them. The [D8 five-form maps](../duality/orbit8/README.md)
may depend on the suffix. In contrast, for one common linear map
on E in the original word parameter below relative cut 1305,
[D11](../duality/orbit11/README.md) excludes five forms on thirteen
or fewer positions. [D13](../duality/orbit13/README.md) uses five
common trits on 324 positions, with a sixth linear form tested
only for zero on 25 ambiguous keys. The extra form uses 20 of the
same positions. This supplies a decoder with a conditional bit
and leaves five common linear readings alone undecided.

The normalized seven-output theorem in §7 uses projected A and B,
with no labeled parent supplied. Its support counts slots after
joint reduction. Neither that count nor the number of trits in the
residue formula measures the cost of constructing the input jets.

### A bound on reusing readings

Center each function at 257 initial zeros separately on each of
the four suffixes. Work on $14\le z\le257$. A full common linear
five-trit solution has **zero intersection** with each of the
[D12](../duality/orbit12/README.md), [D13 Gram and D13 relaxed](../duality/orbit13/README.md)
centered output spaces separately. Thus even after changing basis,
the correction to any of these maps must have rank five.

**Proof.** Each candidate has 220 codes on a single suffix from 37
through 257, so its five centered functions are independent. On
each suffix a successful solution must distinguish 242 predictions
among 244 rows. Only (251,252) and (254,255) may merge. At least
one merger is necessary. Delete the later row of each merged pair.
If both pairs merge, append the negative sum of the remaining
vectors, which is the one missing code. The completed list contains
every element of $\mathbf F_3^5$ once.

Each nonzero linear combination must therefore take each trit
**exactly 81 times** on the completed list. The
[frequency check](../../audits/chapter18/balance.py) tests all
121 directions of each old space. It permits the three merger
patterns separately per suffix, requiring agreement at each merged
pair. Here is the number of directions passing on each number of
suffixes.

| Old space | 0 | 1 | 2 | 3 | All 4 |
|---|---:|---:|---:|---:|---:|
| D12 | 64 | 32 | 23 | 2 | 0 |
| D13 Gram | 54 | 49 | 14 | 4 | 0 |
| D13 relaxed | 87 | 29 | 5 | 0 | 0 |

An [independent count](../synthesis/s2/capacity.py) obtains the same
table without choosing mergers. A scalar value can occur on at most
81 distinct predictions, since only 81 five-vectors map to it.
Count a prediction twice across different scalar values if its two
rows take different values. Centering just permutes the three bins.
Every old direction violates capacity on at least one suffix.
Any nonzero combination annihilating the correction would give a
shared direction, proving the rank assertion. D13's lower moments
alone allowed all 121 individual D12 directions. Existence with
entirely new readings remains open.

**Exact criterion for the four large fibers.** Fix one merger
pattern per suffix for the entire map and enforce its equalities.
On the completed lists balance in all 121 directions is also
sufficient. Count unordered pairs of rows agreeing after projecting
onto a direction. Summed over directions, the count on each list is
$$
  121\cdot3\binom{81}{2}=40\binom{243}{2}.
$$
Distinct five-vectors agree in exactly $(3^4-1)/2=40$ projective
directions, those annihilating their difference. Equal vectors agree
in all 121. Equality of the counts forces every completed vector
to be distinct. The smaller labeled parent fibers must still be
checked separately. This test can reject a partial span as soon as
one of its directions fails balance.

## 9. Counting substitutions invisible on an entire window

Fix a tangent substitution $tU$ with $U(0)=1$, keeping its unit
through degree n. Suppose it fixes the class of $t^I$ modulo cubes
below $I+e$, where $3\nmid I$ and $0\le e\le n+1$. Consider the
action on the projected absolute window $[J,J+w)$, $0\le w\le n+1$.
The kernel fixes every vector there. A particular arithmetic jet
can have a larger stabilizer.

**Count.** Call a shift $1\le d\le n$ free if $d\ge e$ or
$3\mid I+d$. Call it visible if some i and $i+d$ both lie in the
window and neither is divisible by three. If D counts the free
shifts that are invisible, the kernel has cardinality $3^D$.

Indeed [D10](../duality/formal10/README.md) gives independent
coordinates $[t^d]U^I$ at the free shifts. For $w\ge4$,
[D12](../duality/formal12/README.md) forces $U-1$ to have order
at least $w-2$ in the kernel. Its square then vanishes below w.
All positive coefficients of $U^i$ in range are therefore i times
those of U. Conversely, three consecutive possible sources always
include one surviving source with surviving destination. Vanishing
of the visible powered coordinates thus forces the same initial
depth on U by power reflection. The remaining column equations
are exactly vanishing at the visible shifts.

**Short windows.** Widths zero and one see no positive shift.
At width two only shift one can occur and its equation is linear.
At width three write $U=1+at+bt^2$ modulo $t^3$. For
$J\equiv0,1\pmod3$ only shift one is visible, forcing $a=0$.
For $J\equiv2$ only shift two is visible. The equation is
$2b+a^2=0$, since $U^3=1$ modulo $t^3$. For $I\equiv2$ this
sets the second powered coordinate to zero, possibly already
required. For $I\equiv1$ the second coordinate is b and is always
free. The equation prescribes it uniquely from a. Hence the same
count holds even though the visible coordinate need not vanish.

For widths at least four the [Lean proof](../duality/formal13/README.md)
verifies the count. The short-window argument is a paper proof. A
[direct replay](../duality/orbit13/windows.py) compares the count
with substitution for $0\le n\le6$, $I\in\{1,2,4,5\}$,
$0\le J\le5$ and every allowed e and w.
