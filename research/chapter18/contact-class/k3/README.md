# K3 · How much discrepancy must accompany contact?

Paper III research note · [K1](../README.md) · [K2](../k2/README.md) ·
[D3](../../duality/orbit3/README.md) · [Forecasts](prediction.md) · [Roadmap](../ROADMAP.md)

Two distinct questions have different answers.

* **Transport.** At every level $j\ge5$ the least companion layer
  for the negative graph in the family below is $j-1$. It recovers
  the entire sparse response state. One fewer layer can give wrong
  contact after a single common pair.
* **Recovery at one stop.** With orientation fixed, joint projected
  jets determine depth on the 9,000 ties tested. We give the exact
  two precision thresholds at each of four scales. Reversing the
  parameter still gives D3's counterexample.

These are research arguments conditional on the chapter response
windows, with finite computations outside Lean. All cuts are exclusive.

## 1. A sharp companion for the negative graph

After any number of initial zeros and $2j+1$ units, $j\ge2$, put
$M=3^j$. At a tie use the [K1 measurements](../README.md)
$x,s\ne0$, $\epsilon=xs$, $E=sB-A^2$, $g=s(A+B)$,
$H=g^7+g^5E+E^3$. Write $Q_b$ for reduction modulo $3^b$-th
powers, with $Q_0=0$. Consider the observation
$$
 (M,x,s,\ H\bmod t^{15M},\ [E]_{Q_b,\,5M-1}).
$$

**Theorem.** For $b=j-1$ this determines the negative graph
at every later tie reached by a supplied string of unit pairs,
including paths through a zero second trit. It detects silence
or returns the exact first negative offset and its trit.
For $j\ge5$ no smaller b suffices even for the depth of the
next tie when both candidate children have negative hits.

### Inversion

By [sparse support](../../support/README.md) denote the coefficients
of A and B below $3M,5M$ at slots $3M-M/3^i,5M-M/3^i$ by
$a_i,b_i$ for $0\le i\le j$. Then $(a_0,b_0)=(x,s)$ and
$b_j=0$ since the last second response is a cube in this window.
Let $e_i$ be the E coefficients at B slots and $c_i$ those of
$\epsilon H$ at $15M-M/3^i$. The support square rule and
[K1 centered row](../README.md#2-from-depth-to-contact) give
$$
 e_0=0,\quad e_i=xa_i+sb_i\quad(i\ge1),\qquad
 c_0=1+\epsilon e_1,\quad
 c_i=sb_i-xa_i+\epsilon e_{i+1}\quad(i\ge1),
$$
with $e_{j+1}=0$. In particular the isolated 1 in $c_0$ matters.

For $i\ge1$ the E exponent has 3-adic valuation $j-i$.
Thus layer $j-1$ at the indicated cut retains precisely slots
2 through $j-1$. The graph supplies both missing ends,
$e_1=\epsilon(c_0-1)$ and $e_j=-c_j$. With
$u_i=c_i-\epsilon e_{i+1}$ recover
$$
 a_i=x(u_i-e_i),\qquad b_i=-s(u_i+e_i).
$$
These signs use $2=-1$. The observation is equivalent to the
sparse lists on this locus. This is a reduction from full response
jets, without a minimal dimension claim among arbitrary encodings.

All slots are unchanged under any common order-one substitution.
Indeed each exponent $LM-M/3^i$ for odd $L=3,5,15$ is even
and divisible by $M/3^i$. Frobenius puts the first possible
change at or beyond $LM$. This also explains why the slot
calculation, though performed in word coordinates, defines an
intrinsic state on these arcs.

### Transport and contact

Use [the pair recurrence](../../blocks/predict.py). For pair p,q
put $z=b_0-p$, $v_i=b_i+pxa_i$ for $i\ge1$. Pad with zeros.
The next lists have constants $x,z$ and
$$
 a'_1=a_1+p-qz^2,\qquad
 a'_{i+1}=a_{i+1}+pxa_i+qzv_i,\qquad
 b'_i=v_i\ (1\le i\le j),\quad b'_{j+1}=0.
$$
This update makes no division by z. Iterate on lists and read
the graph whenever the second constant is nonzero. For the
first surviving slot i at scale m the [prescribed transfer](../../contact11/README.md)
gives $h=15m-m/3^i$, $J/d=(9-3^{-i})/378$, and normalized
difference trit $-c_i$. If no slot survives, only $h\ge15m$
and $J/d\ge1/42$ follow here. The state does not transport
positive coefficients.

### Why every level needs that layer

Lists below are in increasing slot index, including zero. The two
parents in each row share x,s and the whole c list. Their E lists
differ only at index 2.

| j | Parent units in order | x,s | c | e in order | Append | Child c in order | First indices |
|---|---|---|---|---|---|---|---|
| 5 | `11122221122`, `12112112221` | 2,2 | 120000 | 000000, 001000 | 12 | 0210000, 0022000 | 1, 2 |
| 6 | `1211211222112`, `1221121211111` | 2,1 | 0022000 | 0101000, 0111000 | 22 | 00021000, 00001000 | 3, 4 |

The [sparse replay](sparse.py) checks the lists and independently
recomputes each parent and child negative graph with integer ghosts.
Insert any number of `2211` blocks immediately **after the first
unit**. From the one-unit state $(2,1)$ with zero tails, `22`
changes the second constant to 2 with zero injection. Then `11`
restores 1 with zero injection. The recurrence commutes with
trailing zero padding. Hence each insertion raises j by two and
preserves every displayed slot up to padding. The distinguishing
E exponent always has valuation $j-2$ and disappears at that
layer. Both parities follow. The same lists apply after any initial
zero run by the support lemma.

The weaker leading-term proposal already fails at $M=81$.
For `111111122` and `121111112` the signs and leading term
of H agree, yet the second tie-producing choice gives child
depths 3564 and 3618. Conversely no full H collision with differing
child depths occurred through nine parent units with 0 to 4
zeros. At seven and nine units the full signed parent jets were
already distinct throughout those samples. The theorem above
concerns the **negative** truncation of H.

## 2. Sharp joint tangent cuts on genuine histories

Keep M,x,s. Observe $[E],[H]$ in $Q_1$ under **one common**
$f=t+O(t^2)$. At each length take every unit word yielding a tie
and prefix 0 through 4 zeros. In the rectangle of cuts up to
$(6M,16M)$, the depth h is determined on that sample exactly
when both cuts reach the following thresholds.

| M | Ties | E cut | H cut | Lower-bound pair | h in order |
|---:|---:|---:|---:|---|---|
| 9 | 120 | 51 | 141 | `21121`, `21221` | 132, 126 |
| 27 | 400 | 162 | 432 | `1221121`, `1221122` | 396, 378 |
| 81 | 1,760 | 485 | 1295 | `211122122`, `212212212` | 1134, 1206 |
| 243 | 6,720 | 1452 | 3882 | `21212221221`, `22211122211` | 3402, 3564 |

All depths in the scan lie below $16M$, so this also determines
$J/d=(h-6M)/(378M)$. In the fixed word parameter even full
projected H alone separates depths here. Neither statement
extrapolates to arbitrary lengths or zero counts.

### Upper bound by shortening precision

Use the [D3 shift test](../../duality/orbit3/README.md) recursively.
Start with projected P equal to projected H. Record the heads
of E and P, counting silence as a separate value. For absolute
head degrees i and l, take $k=l-i\ge10M$ divisible by three.
Cancel the head by $P\gets P-c t^k[E]$ with c the leading ratio.
At each step reduce the P cut L to
$$
 \min(L,L_E+k,l+3^{v_3(k)}).
$$
Stop on silence or inapplicable spacing. This is a tangent
invariant sequence. The multiplier preserves cubes and
$f^k-t^k$ has order at least $k+3^{v_3(k)}$. Each step uses
only previously certified precision. For the equal relative
cuts used here the middle bound is automatic.

At the full cuts, 64,832 unequal-depth pairs at scale 243
share signs and projected heads. The first cancellation separates
53,417, the second 10,815 and the third 600. For instance
`12111222122` and `12121212212` have both initial heads
$(296,2)$ relative to $4M,14M$. Shift 2430 leaves $(404,1)$.
Shift 2538 permits only relative cut $404+27=431$, yet the
new heads at 428 and 422 already distinguish them. The
[scan](scan.py) and [sharp replay](sharp.py) repeat the test
at the smaller tabulated cuts from scratch. No unequal depths
remain in a common signature. A finite decoder can therefore
look up h by this signature.

### Lower bounds using the stabilizer

At a visible monomial $at^i$, write $f=tU$ with $U(0)=1$.
The tangent stabilizer in the quotient consists exactly of units
with $U^i-1$ supported at relative d with $3\mid i+d$ through
the available precision. Raising principal units to i is
triangular with invertible diagonal i. Consequently, also for
a jet with higher terms, matching a target with the same visible
head leaves one free coefficient of U at each such d. Else
the multiplier of the new coefficient is $ia\ne0$ and forces it.

For every displayed pair set free coefficients to zero and align E
to its full cut. Direct substitution in both jets puts the first H
mismatch exactly one below its tabulated cut. Reverse the roles,
aligning H completely. The E mismatch is one below its own cut.
These two substitutions prove necessity on both faces even if
the other jet is supplied in full. [Certificates](sharp.txt)
give U in increasing degree. The D3 negative substitution for
the seven-unit pair is rechecked separately. It aligns both jets
in full and is excluded by the tangent hypothesis.

## 3. Reproduction and evidence

Run from `research/chapter18/contact-class` with Python 3.9+,
NumPy, C++17, GMP and assertions enabled.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B k3/sparse.py "$tmp/ghost" | diff -u k3/sparse.txt -
python3 -B k3/sharp.py "$tmp/ghost" | diff -u k3/sharp.txt -
python3 -B ../duality/orbit3/seven.py | diff -u ../duality/orbit3/seven.txt -
~~~

The scan uses integer ghosts through $6M-1$ at five and seven
units and $8M-1$ at nine. To generate eleven units it applies
the [two-step windows](../../realize/README.md#two-unit-steps)
at $m=81$ through absolute degrees $12m-1,18m-1$ from stripped
inputs below relative $4m$. The cube uses only $2m$ input terms,
the shifted fourth power and square at most $4m$, and the remaining
terms at most $2m$ beyond their leading orders. All eight boundary
words are checked directly through $6M-1$. The simplified graph
uses $H=A^5B+E^3$ modulo $t^{16M}$ since replacing g by sA
and $g^2+E$ by sB costs at least $2M$ relative degrees.
The [sparse certificates](sparse.txt) include both sharpness bases.
