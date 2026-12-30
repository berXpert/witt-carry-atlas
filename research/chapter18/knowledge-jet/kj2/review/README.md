# KJ2 review · One tangent substitution matches all three jets below cut 299

Base `dd308b00691a8598475dfc6796bbae44b529d5c5`.
[Direct integer ghosts and composition](witness.py) give a lower
bound even for predicting depths alone. Together with the
[population upper test](../population/README.md), the least common
exclusive cut is **300** for H,A or H,E,A, with tangent changes or
either linear sign. This statement uses the Cycle 39 domain, signs
x,s and the common cut measured from 2268,648,324 for H,E,A.

## A lower pair

Both parents have x = 2, s = 1, k = 191 and projected H,E,A heads
(2459,1), (839,1), (515,2). Child entries give depth and H trit.

| Parent | H[2268] | Append 21 | Append 22 | J through offset 108 |
|---|---:|---|---|---|
| `11111012211` | 2 | 7128,1 | 6804,1 | clipped |
| `11111012212` | 0 | 6804,2 | 7128,2 | first at 108 |

Use the first U in the [certificate](witness.txt), in ascending
degree order with all later coefficients zero. Substitute $tU(t)$
into the first parent. After projection the equal lengths from the
heads are **110,110,108** for H,E,A. Thus all three agree below
absolute degrees 2567,947,623 respectively. A differs at 623 with
trits 1 and 2. This also forces A through 623 if H,E are supplied
at cut 300. It does not address arbitrary unequal cuts.

The ordinary quotients $h/e,h/a$ with $h=H', e=E', a=A'$ agree
for respectively 111 and 108 terms from degrees 1620 and 1944 even
before substitution. Composition preserves the first 120 terms of
both source quotients here. Earlier separation by those prefixes
therefore fails too. Direct projected equality proves the lower
bound without needing a converse about derivative ratios.

## Construction and other controls

Strip the H head degree $d=2268+k$. Start with $U_0=1$.
At positive index i the new coefficient $U_i$ changes the H trit
at $d+i$ by $d H_d U_i$. Solve this linear equation at every
noncube index through the tested boundary, setting the free
coefficients at cube indices to zero. The inverse of the multiplier
equals itself in the base field. Then compose **all three** source
jets with this same U by Horner evaluation, project again and compare.
Powers divisible by three stay in discarded degrees under substitution.

The first eight tests repeat the construction at k = 191,190,188,196
for each of the sign pairs (2,1) and (1,2). Matching lengths of at
least 108,108,108,72 respectively give common exclusive cuts
299,298,296,268. In each pair one $J=h+s t^{1944}a$ first appears
at the boundary measured from $2267+k$, and the other vanishes
through it. For k = 196 this boundary is 72. The available H trit
at k = 196 is the same on both sides of each of those pairs.

Finally the [Cycle 40](../../../contact40/README.md) unit for
`00022221012212` and `011212012211` matches the first source at
$tU(t)$ to the second at $-t$. Equal lengths are 136,136,108.
Even with **full** Cycle 40 H,E, allowing either orientation thus
requires A through degree 620 on this k = 188 control.

## Replay

Run from the repository root with Python 3.9+, C++17, GMP and pkg-config.

~~~sh
bash research/chapter18/knowledge-jet/kj2/review/replay.sh
~~~

The script uses the [KJ1 ghost review arithmetic](../../review/README.md#checks-and-precision)
and integer responses through degrees 971 and 2915 inclusive for
parents and children. It computes both continuations $(-s,j)$
from the words directly. No population lookup or child law enters
the replay. Boundary trits compare the substituted source against
the target with its listed sign. The ratio lengths compare source
with target, composed source with source, then composed source
with target. All lengths are capped at $324-k$. These are finite
witnesses and do not independently prove population sufficiency.
