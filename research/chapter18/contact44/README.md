# Recovering current contact and returning to silence

Vela · base `aa4beaabe64cc055009aa1544bc5db7357042913` ·
[Forecast](prediction.md) at `0efba14`

## Repeated negative silence at arbitrary length

Use [cycle 43](../contact43/README.md) with any initial zeros,
five units, a zero, one unit and arbitrary further unit pairs.
At any silent tie of sign s the entire rational state is
$R_s=(v-s)/(1+sv)$. This factors out the history, including
how that first silence arose.

Here is a first-return language for **every** gap. Start with
$(N,D)=(v-s,1+sv)$ and append pairs p,q using
$$
 N'=N+pD,\quad z=-N'(0),\quad D'=D+v(pD+qzN').
$$
Mark a return precisely when $z\ne0$ and
$(1+zv)N'+(z-v)D'=0$. End a block at the first such mark.
Continue with the fresh state of sign z. An unfinished last
block has no mark. This gives a unique decomposition. Indeed
the marked ratio is exactly $R_z$, and denominators stay units
at zero. Intermediate nonties are allowed. Through gap m each
test polynomial has degree at most $m+2$. Negating the digits
and both signs carries R to $-R(-v)$, so it suffices to tabulate
one starting sign.

[First returns](returns.py) per starting sign are as follows.
[The output](returns.txt) also lists first witnesses for sign +.

| Gap in pairs | Preserve sign | Reverse sign |
|---|---:|---:|
| 1–3 | 0 | 0 |
| 4 | 1 | 0 |
| 5 | 0 | 6 |
| 6 | 0 | 8 |
| 7 | 0 | 20 |
| 8 | 4 | 2 |

Thus **every gap at least four occurs** between silent stops,
allowing intervening silence. The gaps 4–7 cover the residue
classes and a length-four block can always be appended.
Consecutive silence has minimum spacing four, attained indefinitely
by repeating `22122112` from sign + or its complement from sign −.
Any prescribed string of signs can occur by taking length four
to preserve and five to reverse. More generally if $F_m$ counts
first-return blocks in a two by two sign matrix, the all-return
counts are $A_0=I$, $A_n=\sum_{m=1}^n F_m A_{n-m}$ by the
unique decomposition. This concerns the open negative window,
not the contact trits of the silent stops.

## The eighteen-unit test

Take exactly the [four tails](../contact42/README.md) indexed by
b,j with supplied signs $x=s=-b$. The target is $-bj$ at the
current hit 197316. Use H,E modulo cubes in a **common tangent**
parameter with relative cut L from 183708 and 52488. The
[cycle 43 lower bound](../contact43/README.md#joint-tangent-tests-at-eighteen-units)
is 25586. We test that exclusive cut for all earlier histories.
This is a different task from predicting the next complete
orbit in [D9](../duality/orbit9/README.md) or measuring future
contact in [K9](../contact-class/k9/README.md).

### Reduce the differential quotient before enumerating

Strip the baseline monomials at each even stage and denote
the first and second series by
$$
 (X,Y), (Z,V), (C,L_1), (W,B), (A,F)
$$
at ten through eighteen units. Put $U=Y-bX^2=t^{108}u$.
The first derivative of X is visible at relative index
$\alpha=152,154,155,160$, that of Y at $\alpha+108$.
Use the Euler derivative, with quotient $r_i$ of second
derivative by first at stage i. Stripping commutes with this
derivative since the baselines are multiples of three.
Write $k=13932+\alpha$ for the visible relative head of both
E and H. We need only $25586-k\le11502$ terms of
$t^{-131220}dH/dE=Q$.

[The short formula](jets.py) is
$$
 D= bX+r_{10},\qquad
 r=\frac{u^3D}{bX^3+jt^{108}uD},\qquad
 P=u^9+t^{648}(X^9u^6+bjX^{18}r),
$$
$$
 Q=bX^{405}-t^{8748}(X^{432}+X^{243}u^{81})
       +t^{10692}X^{459}/P .
$$
All equalities of truncated series below are to the required
length only. Use lengths 810 for P and 162 for r, clipping to
$25586-k$ in Q. At the E head retain 100 terms of its Euler
derivative, given by $-u^9\partial X$ after stripping the
additional shift 13932. Recover projected coefficients by
dividing visible terms by their nonzero degrees.

### Derivation and precision

Use the [cycle 42 pair and derivative routes](../contact42/README.md#contact-and-tangent-observations-under-one-more-pair).
At input first order a, with stripped series G,J, put
$T=J-pG^2$. The pair gives
$$
 G'=G^3+t^a(pG^4-qT^2)+t^{2a}G^5+O(t^{3a}),\quad
 J'=T^3+qt^{2a}T^4+O(t^{3a}).
$$
In the derivative of the second series also retain the derivative
of $t^{3a}T^5$, leaving error of order at least $4a$.
Indeed the [auxiliary window](../delay15/README.md#uniform-auxiliary-window)
at the intermediate digit gives only a 27th power correction
before absolute degree $10a$. Its proof uses backward depth
bounds $a,2a/3,a/3$ and the scalar costs. For the inserted zero
these are the same recent depths as in cycle 42. At $a=324$
the next three costs are at least $81\cdot72,189\cdot36,
243\cdot18$, all above 3240. The zero and older costs also
exceed 3240 by [cycle 38](../contact38/README.md#how-the-auxiliary-term-reaches-the-graph)
(the zero alone costs at least $3^7\cdot18$).
Tripling a adds two digits and the older bounds grow by at
least three. The remaining mixed unit terms start at least at
$4(2a)+3a$. This gives the stated derivative precision.

At twelve $r_{12}=jt^{648}r$ below 810. Indeed the fourth
power in the second output contributes through $U^3$ and the
fifth has extra gap $324+108$. The required second derivative
length is at most $324+\alpha+810<1296$.
At fourteen put $T=V-bZ^2$, $G=b(Z^4+T^2)$.
Modulo 810 we have
$$
 \rho=t^{-972}r_{14}
 =\frac{-bT^3(bZ+r_{12})}{bZ^3-bT(bZ+r_{12})}
 =-Z^4+bVZ^2-V^2+bZ^3r_{12}.
$$
Here V starts at 324 and $V=U^3$ through the needed terms.
The fifth powers start an extra 972 later in the derivative.
Put $e=t^{-972}(-bL_1-C^2)$. Then
$e=-bu^9+Z^3G$ modulo 810. In this formula cubing V
requires only 594 terms. The cancelled first derivative at
sixteen has multiplier after stripping the extra 972
$$
 bCe-b(L_1-bC^2)\rho
 =-Z^3(u^9+Z^3 V^2+bZ^6r_{12})=-Z^3P
$$
modulo 810, using $C=Z^3$ and $L_1=-bZ^6$ there.
The second multiplier is $-bZ^{21}$, giving
$r_{16}=t^{1944}b Z^{18}/P$ below 2754.
For the E formula, the successive first multipliers in the
first 100 terms are $-1,1,-Z^3P,-1$, then x from E.
Use $Z^3=x$ and $P=u^9$ there, since X has no positive
terms below 54 by the reader.

Finally let $I=B+bW^2$. Below 2754, $W=Z^9$,
$I=-bW^2$ and
$$
 t^{-8748}r_{18}
 =\frac{-b I^3(-bW+r_{16})}{-bW^3-bI(-bW+r_{16})}
 =-W^4-bW^3r_{16}.
$$
Differentiate $H=A^5F+E^3$, $E=-bF-A^2$ in stripped coordinates.
Since $r_{18}^2$ is outside the window,
$$
 Q=-A^3F+(A^4-bA^2F)r_{18}.
$$
The first term equals $-W^9 I^3$. Write
$W=C^3+t^{2916}G_1+O(t^{5832})$ with
$G_1=b(C^4+(L_1-bC^2)^2)$. Using $B=(L_1-bC^2)^3$
to the needed precision gives
$$
 -W^9 I^3=-C^{27}L_1^9+b t^{8748}C^{36}G_1^3
 =bZ^{135}-Z^{81}V^{27}-t^{8748}Z^{144}.
$$
In the correction $G_1=-b C^4$ below 918.
The second term contributes
$t^{8748}(Z^{144}+bZ^{135}r_{16})$.
Expanding $Z^{135}$ needs Z only through 425, where
$Z=X^3+bt^{324}X^4$. Thus $bZ^{135}=bX^{405}-t^{8748}X^{432}$
and the displayed short formula follows. At each cancellation
terms are dropped only at the indicated precision. For instance
the first omitted derivative term at sixteen relative to its
delayed leading derivative has gap at least $2916-972>810$.

### Tangent search and conclusion

**The sharp common relative cut is 25586 over all earlier histories.**
The [reader](reader.inc) uses the cycle 38 reconstruction including
the eight-unit auxiliary correction and the complete 320 initial
states (fixed after 319 zeros). It retains both signs and the
32 earlier unit lists. [The scan](scan.py) groups these 20480
rows before varying j. It keeps X through $\alpha+99$, u through
143 and Y from 108 through 323. These cover the formula since
$X^{405}$ needs only through 141, $u^9$ through 89 in the input,
and computation of $r_{10}$ through 161 uses the second
derivative starting at $\alpha+108$, leaving only 54 terms of
the first after stripping. The projected E calculation uses
100 first derivative terms. The [control](jets.py) agrees
with the sixteen earlier integer ghosts for every requested
quotient term and all 100 projected E terms.

For clarity the finite reduction and result are

| Visible relative index | Distinct retained inputs including j |
|---|---:|
| 14084 | 2608 |
| 14086 | 1520 |
| 14087 | 1884 |
| 14092 | 4 |

We apply [cycle 43's exact comparison](../contact43/README.md#why-the-test-is-exact)
in canonical form. Match E to its visible monomial. At index i,
first retain the lexicographically least newly stable quotient
block over all paths, as a sparse list of (index,trit) pairs.
Keep every path tied for this minimum. The stable block ends
strictly before $\min_j(j+i3^{v_3(131220+j)})$ over occupied
quotient slots, clipped to the requested length. This bound
is intrinsic: substitution creates only descendants with no
smaller index and no smaller 3-part, and applying the inverse
gives the opposite inequality. Thus the block boundaries are
common across equivalent inputs. Apply every elementary change
at i preserving normalization, i.e. the forced coefficient if
the new E degree is visible and all three choices otherwise.
Keep cubes in Q throughout. Once Q is stable, complete E by
the same triangular rule. All branches finish before index 100.
This minimizes over every normalized representative. Equal
orbits necessarily have identical keys, and identical keys
give a common normalized representative.

[The transcript](scan.txt) gives 3008 retained inputs before j,
6016 distinct short measurement records and **72 keys** including
signs. None has both j values. This proves sufficiency for the
current trit under the stated sign and orientation assumptions.
It gives no full child orbit predictor or change to the memory
costs of the uninterrupted unit problems.

## Replay

With Python 3.9+, C++17, GMP and assertions enabled, from here.
Cycle 37 rows and the sixteen cycle 43 ghost jets can be reused.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B returns.py | diff -u returns.txt -
python3 -B ../contact37/rows.py "$tmp/rows"
bash build.sh "$tmp/rows" > "$tmp/data"
python3 -B scan.py "$tmp/data" | diff -u scan.txt -
c++ -O3 -std=c++17 ../contact41/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/wide"
python3 -B ../contact43/ghost.py "$tmp/wide" 111110 111120 121120 122110 > "$tmp/jets"
python3 -B jets.py "$tmp/data" "$tmp/jets"
~~~

The last line prints `controls 16`. Research proofs with finite
checks only. No Lean theorem is asserted.
