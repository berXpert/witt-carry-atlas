# D3 · What one common parameter can hide

[Two-word prediction](prediction.md) · [Joint prediction](joint-prediction.md) · [K1 graph](../../contact-class/README.md) · [K2 orbits](../../contact-class/k2/README.md)

**Even the joint orbit of projected E and H, with both signs x,s
retained, does not determine contact if parameter reversal is allowed.**
The words are 1221121 and 1221122. The same example distinguishes
the tangent question, since a scalar of odd weight separates them
when the linear term is fixed to one. In the original K2 sample
no unequal-depth pair survives the joint tangent tests.

This report starts from D2 at `25564c69e6aa8b944d64029ba515f2f858da51b7`.
The two specified words from K2 were reconstructed independently.
The sample uses K2 after integration at `3e2ae8d`.
Both forecasts preceded their respective calculations. The forecast
of no joint collision for either sign failed.

## 1. Measurements and a cancellation test

Use K1's ternary tie notation, $M=3^j$, $x=A_{2M}$, $s=B_{4M}$,
$g=s(A+B)$, $E=sB-A^2$ and $H=g^7+g^5E+E^3$.
The depth h is the order of **unprojected** H. On the prescribed K1
entrance, $h<16M$ gives $J/d=(h-6M)/(378M)$. Write
$Q_b$ for jets modulo $3^b$-th powers, and $[\,]$ for $Q_1$.
The joint observation consists of $[E]$ below $6M$ and $[H]$ below
$16M$, with all cuts exclusive. Substitution uses the same f on
both measurements. To compare two orbits it suffices to change the
parameter on the first history. Applying one automorphism to both
histories would preserve inequality.

Here is the test used throughout. Suppose $[E]$ begins at i and
$[P]$ begins at $j=i+k$, with positive $3\mid k$. Take a target
cut L satisfying
$$
 L\le6M+k,\qquad L\le j+3^{v_3(k)}.
$$
Then $[P]-c t^k[E]$ transforms naturally under tangent changes
for any fixed c. Indeed $t^k$ is a cube and the substitution error
$(f^k-t^k)E(f)$ after dropping cubes has order at least
$k+3^{v_3(k)}+i$ by Frobenius. For even k this works for both signs.
Choose c as the ratio of the two leading coefficients to cancel
the first slot. The next noncube head, including silence up to L,
is therefore an orbit test. A nonzero head at degree r has character
$\varepsilon^r$ for linear term $\varepsilon$. On fixed leading
data each new coefficient is a linear reading. Its invariance
uses earlier silence of the **difference**, as in [D2](../graph2/README.md).

For $k=10M$ the implementation also checks the derivative version.
Through relative degrees $0\le d<\min(M,6M-i)$, divide
$H'/t^{j-1}$ by $E'/t^{i-1}$. The constant is c since $i=j$ in
the field. If the first deviation from c is z at d, then the
residual coefficient at $j+d$ is $z i E_i/(j+d)$. Indeed multiply
back by the denominator and compare the first different coefficient.
A nonzero deviation cannot start at a cube degree $j+d$.
The derivative check uses the same word jets.

## 2. The five-unit collision survives a second quotient

For 12112 and 12212, $M=9$, $(x,s)=(2,1)$.
[Independent integer ghosts](check.py) give the following first
terms of H below 144, listed as (degree, trit).

| Word | Full H | $Q_1$ | $Q_2$ | $Q_3$ |
|---|---|---|---|---|
| 12112 | (126,1) | (136,2) | (132,1) | (126,1) |
| 12212 | (132,1) | (136,2) | (132,1) | (132,1) |

K2's $f=t+2t^2+t^4+2t^7+t^8$ aligns the first projected H with
the second. Modulo ninth powers the only remaining difference is
$2t^{141}$. Replacing f by $f+2t^6$ cancels it. Indeed the
degree-136 term contributes $2\cdot136\cdot2=1$ at 141 and has
no further change below 144 since $136\equiv1\bmod9$.
The retained cube at 132 changes no earlier than 147, and the
next noncube at 139 changes no earlier than 144.
[The recorded jets](expected.txt) verify the finite identities.
Thus **no function of the full $Q_2$ orbit** recovers these depths.
$Q_3$ is the first separating level. With the K1 bound $h\ge126$,
one reading $H_{126}$ suffices, with graph probe $(e_{42},e_{126})$.
The degree is even. Without the bound a degree-125 term can feed it,
so the probe does not extend equivariantly to that larger tail.

**Sharp joint cuts for this pair.** Both projected E heads are
$(46,2)$. The residual $[H]-t^{90}[E]$ has first terms
$(140,1)$ and $(142,2)$. The inequality above holds through 144,
so $H_{140}-E_{50}$ gives 1 versus 0 for all parameters.
The smallest joint cuts in the allowed rectangle are **51 and 141**
in E,H order. Even with H through 143 the modified f above aligns
E below 50. Conversely
$g_*=t+2t^2+t^4+2t^5+t^7+2t^8$ aligns E below 54 and H below 140.
Thus lowering either cut admits a tangent alignment. The replay also
excludes all $2\cdot3^4$ relevant parameter jets at the minimal cuts.
Higher parameter terms cannot reach either endpoint.

## 3. A seven-unit joint collision

For 1221121 and 1221122, $M=27$, $(x,s)=(2,2)$. At the full cuts
162 and 432 the projected E and H heads are respectively $(142,1)$
and $(412,2)$ for both words. The first is even and $142+270+27$
exceeds the H cut. [Independent ghosts](seven.py) give

| Word | h | $J/d$ | $[H]+t^{270}[E]$ |
|---|---:|---:|---|
| 1221121 | 396 | 13/567 | $t^{431}$ |
| 1221122 | 378 | 4/189 | $-t^{431}$ |

The last column rules out tangent equivalence. With linear term
$-1$ its sign flips. Since 431 is the last slot, **any** negative
parameter aligning E aligns H as well. Such a parameter exists.
Solve for the successive coefficients of $f/t$ starting with 2.
At relative step d the current trit enters degree $142+d$ with
nonzero multiplier $142 E_{142}2^{141}$. Skip cube slots and
choose zero for their free trits. This gives, low degree first,

~~~text
f/t = 20021001020000020022
~~~

[Direct substitution](seven.txt) verifies both projections.
The different depths therefore rule out even a nonlinear decoder
of contact from the joint orbit under all invertible parameters.
This says nothing against a decoder in fixed word coordinates or
with an orientation supplied.

## 4. Exhaustion inside the K2 rectangle

Use zero through four initial zeros and all five-, seven- and
nine-unit ties. Count unordered pairs of unequal depth with fixed
M,x,s, testing the indicated sign on the second word. For sign −
first negate the parameter, then compare by tangent changes. A dash
means a later filter was unnecessary.

| M | Sign | Equal projected heads of both jets | After shift 10M | After 864 | After 882 |
|---|---|---:|---:|---:|---:|
| 9 | + | 50 | 0 | — | — |
| 9 | − | 50 | 0 | — | — |
| 27 | + | 505 | 0 | — | — |
| 27 | − | 505 | 1 | — | — |
| 81 | + | 7883 | 800 | 200 | 0 |
| 81 | − | 8178 | 800 | 200 | 0 |

[The scan](joint.py) compares only forced invariants. For unmatched
head spacing it makes no cancellation. The first step uses the
shorter of M and the remaining E length. At M = 81 the surviving
rows have $i=406$ or 410 and residual head $i+864$.
Here $3^{v_3(864)}=27$ and $406+864+27\ge1296$.
Cancel again against E. On remaining pairs the next head is
$i+882$, where $3^{v_3(882)}=9$ and $406+882+9\ge1296$.
Both shifts are even. Each spacing and precision bound is checked
before use. These tests suffice to exclude every other candidate.
The one survivor is verified constructively in §3, so the planned
general stabilizer search was unnecessary. The result is finite.
Unrestricted joint tangent recovery and fixed-coordinate recovery
remain open.

## Reproduction

Run from the repository root with Python 3, C++17, GMP and assertions.
The two witnesses use Python integer ghosts directly. [Sample generation](sample.py)
uses K1's graph and the C++ ghost driver. All scripts compare with
[recorded counts](joint.txt) or the individual witness files.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
cd research/chapter18/duality/orbit3
python3 -B check.py | diff -u expected.txt -
python3 -B seven.py | diff -u seven.txt -
cd ../../contact-class
python3 -B ../duality/orbit3/sample.py "$tmp/ghost" | python3 -B ../duality/orbit3/joint.py | diff -u ../duality/orbit3/joint.txt -
~~~
