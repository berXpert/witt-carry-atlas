# Orientation decides joint prediction

Vela · base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41` ·
[Forecast](prediction.md) at `a2f5da2`

**The simultaneous projected H,E orbit predicts both signed
children for tangent changes. It fails even for depths if the
linear sign is forgotten.** This distinction holds on the full
[cycle 39](../contact39/README.md) domain. At sixteen units all
ties hit strictly before the center. The eight latest cases come
from tied fourteen-unit parents, reversing the forecast.

## Readings and a negative certificate

Take arbitrary initial zeros, five units, one zero and five
units $b,a,c,p,q$. Supply $x=-b$ and $s=b-a-p\ne0$ in
$\mathbf F_3$. Keep H below 2592 and $E=sB-A^2$ below 972,
each modulo cubes. Apply one substitution to both, with linear
coefficient 1 for the tangent action or either sign in the full
action. The answers are the depth h and H trit at twelve units
on each of the continuations $(-s,j)$, $j=1,2$. Multiplying
the trit by $(s-(-s))x$ gives the centered answer.

[Direct integer ghosts](joint.py) test the prior equal-ratio-head
pair `11111012211`, `11122012212` first. Their common projected H
head $(2459,1)$ forces positive linear sign and their common first
noncube term of $dH/dE$ is $(1739,1)$. Of the three possible
first nonlinear coefficients all survive at the first step but
none survives the second. The test composes H and the ordinary
quotient of derivatives to the stable precisions proved below.
Thus this pair splits, as predicted.

A different pair at $x=2,s=1$ gives the obstruction.

| Parent | H[2268] | Append 21 | Append 22 |
|---|---:|---|---|
| `00022221012212` | 0 | 6804,2 | 7128,2 |
| `011212012211` | 2 | 7128,1 | 6804,1 |

The [certificate](joint.txt) lists the coefficients of U from
degree zero through 135. If the displayed parents are numbered
1 and 2 then
$$
 H_1(tU(t))\equiv H_2(-t),\qquad E_1(tU(t))\equiv E_2(-t)
$$
after projection at the stated cutoffs. Their projected orders
are 2456 and 836, leaving 136 coefficients in each test. The
script extends a short sequence of elementary changes by matching
H and checks both equalities directly by Frobenius expansion,
independently of derivative division. Composing on the right by
$-t$ gives a single substitution with linear sign −1.

## Exhausting the tangent action

By [cycle 39](../contact39/README.md#minimal-supplement-to-a-projected-orbit),
within a tangent H head and the supplied signs it suffices to
separate different $H[2268]$. The [reader](ratio.inc) uses the
[cycle 38 reconstruction](../contact38/parent.cpp) on all
$320\cdot32\cdot24=245760$ ties, including the fixed initial
zero state. The [sweep](sweep.py) confirms 90 keys before and
120 after adding this trit. Ambiguity occurs only at stripped
visible H orders $k=152,155,188,190,191,196$, after removing
degree 2268. For these rows the visible order of E after
removing 648 is also k, checked before division.

Ordinary differentiation annihilates the discarded cubes and
the chain factors cancel. Thus the quotient
$$
 dH/dE=t^{1620}R(t)
$$
transforms by substitution as a whole and is available for
$n=324-k$ relative coefficients. The leading denominator after
stripping is a unit. For each nonzero term $R_j$ put
$b_j=3^{v_3(1620+j)}$. An elementary change
$t\mapsto t(1+a t^i)$ first affects that monomial at relative
degree at least $j+i b_j$, by Frobenius. This also bounds
every later change with index at least i, even after earlier
composition. Indeed the descendants of this monomial have
degrees divisible by $b_j$ and no smaller than $1620+j$.
Thus when the next index is i compare R strictly below
$$
 m_i=\min(n,\min_{R_j\ne0}(j+i b_j)).
$$

The sweep checks $m_1\ge81$ on the ambiguous rows, so the first
81 coefficients are tangent invariants. The first noncube term
of the quotient, if any, is also invariant. After grouping by
these tests, retain only the first 30 relative projected H
coefficients and the full R. Deduplicate identical records
within each trit. There remain [12,126 comparisons](sweep.txt)
of unlike trits, respectively 5160, 2678 and 4288 at k equal
to 188, 190 and 191.

Every tangent change factors to finite precision into elementary
changes in increasing i, since the next parameter adjusts just
the next undetermined coefficient of the substitution with
multiplier one. Put $d=2268+k$. At step i the projected H
coefficient at $d+i$ changes by $a d H_d$. If $3\mid d+i$
try all three a, otherwise take the unique required value.
Discarding cubes after each composition is valid since cubes
remain cubes. The sweep checks the stable R prefix before
each step and would report a possible match immediately when
$m_i=n$. It asserts that every requested H coefficient is
available. Every branch fails the quotient comparison. Thus
the truncated test suffices for separation and never has to
decide whether a surviving partial match extends.

Consequently one orientation bit, specifying which tangent orbit
within the full orbit, is sufficient and sometimes necessary.
This is an information bound with an oriented lift available.
It does not give a way to extract that bit from the unoriented
orbit or assert a sharp coefficient cutoff.

## Sixteen units

Continue through three more pairs $(i,j),(f,g),(u,v)$ after q,
allowing **all** intermediate constants including $s=0$. Now
$M=4374$, $D=1458$. Include exactly the ties
$w=s-i-f-u\ne0$. The counts below range over all eleven units
after the interior zero for any fixed earlier history.

| Fourteen-unit parent | 61236 | 64152 | 65124 | 65448 | 65556 |
|---|---:|---:|---:|---:|---:|
| Tied | 476 | 176 | 42 | 2 | 8 |
| Nontied | 464 | 88 | 48 | 40 | 0 |
| Offset from 65610 | −4374 | −1458 | −486 | −162 | −54 |

Use the [cycle 39 precision proof](../contact39/README.md#fourteen-units)
with $P=A_6$ of order 36. Starting from the same ten-unit X,Y
at weight $d=9$, update on each pair $(a',b')$ by
$$
 L=Y-a'X^2,\qquad
 (X,Y,d)\leftarrow (X^3+P^d(a'X^4-b'L^2),L^3,3d).
$$
The input relative error of weight at least $d/2$ moves to
at least $3d/2$ by cubing or shifting, and the pair windows
remain valid at each scale, including vanishing second constants.
Thus retain lengths 5,14,41,122. At $d=243$ the discrepancy
$F=wY-X^2$ starts at relative weight at least 81 by
[cycle 36](../contact36/README.md). Below relative weight 121.5
the graph stripped by $P^{7d}$ is
$X^5Y+P^{-d}F^3$ since $3(121.5)-243=121.5$.

[The recurrence](sixteen.py) first checks every fourteen-unit
tail against the earlier law. It then finds a nonzero term for
every one of the 1344 final ties among 2048 tails. A first
term $c P^k$ gives $h=36(7d+k)$ with H trit $cx^{7d+k}$.
[The signed list](sixteen.txt) records tail, previous tie, h
and trit. Center by multiplying by wx and use
$J/d_{\rm final}=(9+(h-15M)/M)/378$.
[Integer ghosts](audit.txt) test one control per nonempty cell
through response degree 26243.

## Replay

With Python 3.9+, C++17, GMP and assertions enabled, from here.
Reuse the cycle 37 rows if available. The sed step replaces
only the output statement of the earlier reader.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 ../contact38/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B joint.py "$tmp/ghost" | diff -u joint.txt -
python3 -B ../contact37/rows.py "$tmp/rows"
sed '/std::cout.write/ {
r ratio.inc
d
}' ../contact38/parent.cpp > "$tmp/ratio.cpp"
c++ -O3 -std=c++17 "$tmp/ratio.cpp" -o "$tmp/ratio"
"$tmp/ratio" "$tmp/rows" > "$tmp/data"
python3 -B sweep.py "$tmp/data" | diff -u sweep.txt -
python3 -B sixteen.py | diff -u sixteen.txt -
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/fast"
python3 -B audit.py "$tmp/fast" | diff -u audit.txt -
~~~

Research arguments with finite checks. No Lean claim, further
stops, other zero placements or unrestricted recognition result.
