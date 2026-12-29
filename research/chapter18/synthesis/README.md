# S1 · Synthetic Cohomology of Witt Carries

**Chapter 18 synthesis milestone** · Cycle 45 · Contact K11 · Duality D11
Integrated base `ae21e56f50afa1853531880343df8e91e771f136` ·
[Series and assignments](series.md) · [Prediction](forecast.md) · [Replay](check.py)

**Which measurements of a parent determine the same future?**
On four thirteen-unit parents the answer depends on what we ask
of the child. Predicting the next projected orbit takes 1,024
states. Predicting normalized contact at *every* later pair stop
takes four. At the parent itself, withholding sign labels leaves
30 projected orbits. Combining these with the four contact futures
recovers exactly the 48 labeled orbits.

This note gives the common definitions and derives the comparison
from the published state descriptions in the three research threads.
The state counts concern one specified family. The linear comparison
below applies at every finite cut.

## 1. Shared conventions

Work over $k=\mathbf F_3$, with 2 representing $-1$. Write $0^z w$
for z initial zeros followed by a unit string w. For the standard
odd stop $|w|=2j+1$, $j\ge2$, set $M=3^j$ and let A,B be the
[first two responses](../support/README.md). Put
$$
 x=[t^{2M}]A,\quad \beta=[t^{4M}]B,\quad E=\beta B-A^2.
$$
A tie has $\beta=s\ne0$. Keep x and s distinct unless a family
forces equality. On a tie define
$$
 g=s(A+B),\qquad V=g^5(g^2+E),\qquad H=V+E^3.
$$
These polynomials are formed **before** taking classes modulo
cubes. The additive quotient does not support arbitrary products.

| S1 notation | Meaning and translation |
|---|---|
| $J_N$, $q_N$ | $k[[t]]/(t^N)$, $q_N=\lceil N/3\rceil$. Precision N excludes degree N. A last included index i means $N=i+1$. |
| $[P]_N$ | Class of P in $H_N=J_N/FJ_{q_N}$ of Paper I. Plain H is the contact polynomial. |
| $F$, $\mathcal C$, $e_i$ | Cubing, polar Cartier, $t^{-i-1}dt$. D1 writes C for Cartier. |
| $\Gamma$, $\Gamma_+$ | Common invertible substitutions on all absolute jets, and the subgroup with linear term one. Word coordinates use the identity only. |
| $h,r,\tau$ | First nonzero degree of **raw H** in the graph filtration, $r=h-15M$, $\tau=sx[t^h]H$. K1 denotes this centered trit by $C_r$. |
| $J/d$ | Normalized contact excess of the transferred word. J without a subscript is an excess, distinct from a jet space. |
| $p,q$ | Appended unit pair in word coordinates. Paper II uses $P=px$ and normalized constant $x\beta$ in the stable sparse model. Its slot variable and reverse variable are independent of t. |
| $R$, $F_R$ | Paper II reversed ratio and its affine action. The primitive row of K11 is a separate object. |
| $z$, $q_{12},q_{256}$ | Initial zero count and its D6/D7 representatives. Local transition constants called z in those papers are written $\beta-p$ here. |

For a relative cut L from origin a use absolute cut $a+L$.
Substitute before stripping the origin. A common substitution
at one stop need not be the same substitution at another stop.
An orientation-free scalar at the first nonzero degree h requires
even h or extra sign data, since reversal contributes $(-1)^h$.
A coefficient of a nonleading term need not be intrinsic at all.

## 2. One graph, two kinds of obstruction, and their duals

At cut N let $q=q_N$. With degrees zero and one use
$$
 C_N=[J_q\xrightarrow{F}J_N],\qquad
 K_N=[J_q\xrightarrow{(1,-F)}J_q\oplus J_N].
$$
The map on degree one $(u,v)\mapsto v+Fu$ identifies
$H^1(K_N)$ with $J_N$. Its kernel is the graph boundary
and $(0,v)$ gives a section. Forgetting u and reducing v modulo
cubes induces the exact sequence
$$
 0\longrightarrow J_q\xrightarrow{F}H^1(K_N)
 \longrightarrow H_N\longrightarrow0.
$$
Here the injection in graph coordinates is $u\mapsto[(u,0)]$.
At every smaller cut i use $\lceil i/3\rceil$ on the root.
The sequence respects truncation and substitution, with root
orders weighted by three. For strictness, a cube vanishing below i
has its unique root vanishing below $\lceil i/3\rceil$, and a
quotient tail lifts by its noncube representative.

For the contact pair $\kappa=[(E,V)]$ the graph coordinate is H,
and its image is $[V]_N=[H]_N$. **The digit test of Paper I uses
$[E]_N$.** Projecting this graph class does not give that digit
test. Nor can the digit transport law by itself transport H.

Pair $J_N$ with principal parts $P_N=t^{-N}k[[t]]dt/k[[t]]dt$
by residue. Since $\langle t^i,e_j\rangle=\delta_{ij}$,
$\mathcal C e_i=e_{i/3}$ for $3\mid i$ and zero otherwise.
The dual sequence is
$$
 0\longrightarrow\ker\mathcal C\longrightarrow P_N
 \xrightarrow{\mathcal C} P_q\longrightarrow0.
$$
A graph functional is $(\mathcal C\eta,\eta)$ because it must
annihilate every $(u,-Fu)$. Evaluation on $\kappa$ therefore
reads $\operatorname{Res}(H\eta)$. Its restriction to the
injected root gives exactly $\mathcal C\eta$. This proves the
comparison without a choice of complement to the cubes.
The transpose of truncation includes polar parts. For
$S_f v=v(f)$ the transpose is differential pullback by
$f^{-1}$, as proved in [D1](../duality/README.md).

**Example.** On the four parents below, $h=10962=27\cdot406$.
The first coefficient of H dies modulo cubes even though the
graph detects it. In $J_N/F^bJ_{\lceil N/3^b\rceil}$ at
$N>10962$ the first b retaining this degree is four.
Dually $e_{10962}$ lies in $\ker\mathcal C^4$ but not
$\ker\mathcal C^3$. This statement concerns the direct coefficient
of H. [D6](../duality/orbit6/README.md) recovers the same trit
from different data on the restricted arithmetic family.

**Window for contact.** Under the [K1 transfer](../contact-class/README.md)
append 0211022 for $s=1$ or 0122011 for $s=2$, then 00cc for a
unit c. At $N=16M$ and $h<N$ the transferred orders are
$(378M,432M)$ and
$$
 J/d=(9+r/M)/378.
$$
If the graph vanishes through the cut, only $J\ge10M$ follows.
The transfer suffix is separate from a continuation to another
measurement stop.

## 3. When measurements agree

Specify a domain W, a common set S of allowed continuations,
and an output $T(w,u)$ for $u\in S$. Include a distinct symbol
for nontie and retain any eligibility or lower-bound messages
required by the theorem. Define
$$
 w\sim_T w'\quad\Longleftrightarrow\quad
 T(w,u)=T(w',u)\quad\text{for all }u\in S.
$$
Write $\Pi_T=W/{\sim_T}$. A measurement m, including its supplied
labels and parameter convention, suffices exactly when
$m(w)=m(w')$ implies $w\sim_T w'$. Indeed this makes the decoder
on the image well defined, and necessity follows by applying it.
Measurements carry the same information exactly when their
partitions agree. The joint measurement intersects their two
equivalence relations. For a fixed additional alphabet, the
minimum number of extra unrestricted ternary symbols given m is
$\lceil\log_3 b\rceil$, where b is the largest number of distinct
future classes meeting one m-fiber. Index those classes separately
in each fiber. This gives no bound for fixed linear readings.

When allowed continuations are closed under prefixing by a pair,
strict future equality persists after that pair wherever the
new histories are in the domain and the same tests are defined.
For a fixed horizon use only the remaining tests. Never infer
a transition on an orbit quotient from parameter invariance alone.

## 4. A common arithmetic example

Take all $0^z w$, $z\ge0$, with $M=729$ and

| w | $x=s$ | $\tau$ |
|---|---:|---:|
| 1211111121222 | 2 | 2 |
| 1211112121222 | 2 | 1 |
| 2122221212111 | 1 | 1 |
| 2122222212111 | 1 | 2 |

The table identifies w with $(x,\tau)$. Define
$q_{12}(z)=z-1$ for $z=6,9,12$, otherwise $\min(z,14)$.
Define $q_{256}(z)=z-1$ for $z=252,255$, otherwise $\min(z,257)$.

| Question | Data that classify the answer | States |
|---|---|---:|
| Next full projected orbit or nontie for every single pair, [D7](../duality/review7/README.md) | $(x,\tau,q_{256})$ | 1024 |
| Present labeled orbit, [D6](../duality/orbit6/README.md) | $(x,\tau,q_{12})$ | 48 |
| Present unlabeled orbit, D6 | $(\tau,q_{12})$ plus x only if $q_{12}<3$ | 30 |
| Strict contact at every later pair stop, [K11](../contact-class/k11/transport.md) | $(x,\tau)$ | 4 |

For D6 and D7 use the simultaneous $\Gamma$-orbit of E and H
modulo cubes at relative cut $2M$ from $4M,14M$ respectively,
using the child's own M at the child. For K11 use word-coordinate
continuations and output the normalized offset, centered trit
and normalized contact, or nontie. The all-length statement is
the graded transport theorem on these parents.

**Comparison theorem under D6, D7 and K11.** The first partition
refines the second because $q_{12}q_{256}=q_{12}$. The second
is exactly the joint partition of the last two. They each forget
at least one coordinate, and together recover the entire labeled
triple. Neither determines the other. Keep $\tau$ fixed at three
zeros and vary x, or keep w fixed and compare no initial zeros with one initial zero.
In particular the joint state count is 48, not the product 120.

Over the 48 labeled classes the numbers of next-orbit states are
one in 32 classes, two in 12 classes and 242 in four classes.
Indeed among the 256 representatives, eight $q_{12}$ values have
singleton fibers, three have two elements and the saturated class
has $256-8-6=242$. Repeat for the four suffixes. With labels removed
the maximum is 484. Thus the extra unrestricted costs are five
and six trits respectively, agreeing with [D8](../duality/orbit8/README.md).
Each strict contact future instead contains 256 next-orbit states.

**Witnesses.** Five and six zeros followed by 1211111121222 have
equal labeled parent orbits and all the same strict contact answers.
After 12 the projected child orbits first split at relative cut
3890 by D7. Conversely the first and fourth parents at three zeros
merge without labels, but a pair beginning in 2 is a nontie for
the first and a tie for the fourth.

**Two fixed tests suffice at the earliest horizon.** Through
three appended pairs only two strict response functions occur.
At four pairs, 11211221 and 22122112 together distinguish all
four futures. No single continuation through that length does.
The [replay](expected.txt) enumerates all supplied strings up to
six pairs with the K11 decoder. It confirms that a single test
still has at most three outputs through six pairs. Whether some
longer single test separates all four is open here.

## 5. What carries across domains?

[Paper II §§44–47](../synthetic2/README.md#44-the-graph-of-a-reading)
gives another instance of §3. Fix j and the terminal constant
in the stable signed model. On legal ratios through j+1, the
ratio, its low action at width j and the output at the specified
single probe induce the same partition. The forward implication
uses [Reverse45](../formal45/README.md), the reverse uses the
research proof in §46. Evaluating an arbitrary probe need not
separate ratios. Arithmetic access to the chosen input needs
prefix support. This comparison does not identify those ratios
with the four D6 parents.

Likewise the [Cycle 45](../contact45/README.md) common cut 25586
concerns already constructed jets after one interior zero, and
[K11's 265 states](../contact-class/k11/README.md) concern a
nine-unit entrance with a finite decoder and later recognition
rules. Neither count belongs in the four-parent table.

## Replay and evidence

Run here with Python 3.9+ and assertions enabled.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~

The [frozen predictions](forecast.md) precede this comparison.
The script checks the published representative functions through
their constant tails, runs the K11 decoder, and tests polar basis
identities through cut 81. It imports the two D7 representative
functions without invoking the earlier normalization programs.
It does not regenerate D6 or D7 orbits, prove the K11 transport
law independently, or certify the synthesis in Lean.
