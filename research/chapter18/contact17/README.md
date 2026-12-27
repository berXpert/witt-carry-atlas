# A scalar test for the fixed twelve-digit suffix

Base `8606d33e198661b2888dc9205a834419e3522918` · [Forecast](prediction.md) `f9627a3` · [Identities](identity.py) · [Census](expected.txt)

**Inserting `2211` preserves the entire comparison through the
record offset, up to ninth power, for every silent prefix in
this orientation.** This removes the seed restriction from the
[cycle 16 recurrence](../contact16/README.md). The scan gives
a restricted upper bound $J/d\le1102/45927$ for every odd unit
prefix of length 5 through 15 followed by arbitrarily many such
blocks, with the trigger and ending below. We also exclude a
class of longer prefixes by the digit decoder.

## Sparse silence and the missing measurement

Let the cut follow initial zeros and $2j+1$ units, $j\ge2$.
Use $p=3^j$, $T=t^p$ and the [centered coordinates](../contact16/README.md)
$A=x+TC$, $B=1+TD$ after removing $t^{2p},t^{4p}$.
Here x is a sign. Appending `112112121222` gives trigger 2.
Use the [transfer](../contact11/README.md) ending `0122011`
then `00cc` for either unit c. Only this orientation is tested.

Write $a(z),b(z)$ for the two [slot lists](../support/README.md)
without their constants, starting at power zero. Thus $b_1$ is
the constant of b and reads D at $-p/3$. Sparse silence is exactly
$$
 1-a(z)-(x+z)b(z)=0.
$$
Indeed the final test polynomial with coefficients
$G_i+G_0 F_i+F_{i+1}$ is $x(1+xz)^2$ times this expression,
with or without the inserted block. Each slot update is affine
over the polynomial ring for fixed entering constants. Hence
testing zero and the two unit impulses proves both identities
for all lengths. Failure gives an earlier hit before the
[post-sparse window](../contact13/README.md).

Assume silence. Put $c=b_1,d=b_2,e=b_3$, taking missing entries
as zero. With $U=D+(C+xD)^3$, the comparison $-x L_x$ on
**nonnegative** offsets through $51p$ equals
$$
 (U-xU^3+U^9)^{81}+
 (2-c^2)T^{27}+c(d-1)T^{45}+(1-d+ce)T^{51}.
$$
Here $L_x$ is the pulled-back polynomial of cycle 16. Its group
with explicit T exponent zero gives the Frobenius expression by
expansion. All groups with positive T exponent use only the
first three slots. [The certificate](identity.py) checks this
by the cycle 16 monomial error inequality at relative order
$-1/81$ and evaluates all 27 triples per sign. The same check
on the difference between the inserted comparison and the ninth
power gives zero through $459p$ on **every** such triple.
Neither identity requires a longer prefix enumeration.

Thus nine triples per sign cancel the sparse contribution at 51,
namely $d=1+ce$. Actual cancellation requires the Frobenius
contribution there to be $d-1-ce$, and all earlier offsets must
also cancel to improve the record. The sparse data alone cannot
rule this out for formal inputs. For $27\mid p$ set both centered
constants and the positive part of C to zero. Give D the three
positive terms opposite to the displayed corrections, dividing
their exponents by 81. Higher Frobenius powers miss the window.
This constructs formal cancellations with any compatible sparse
lists. Realizability by words remains essential.

## A restriction from the digit decoder

Suppose the cut prefix ends in `21`. Just before that pair the
scale is $u=p/3$ and the second constant is zero. Denote the
centered series there by $C_*,D_*$. Pulling the silence equation
back one pair gives $(z-x)b_*(z)=0$, hence $D_*$ has no negative
terms. [Pulling the comparison back](identity.py) gives, through
offset $153u$ and ignoring negative powers,
$$
 xD_*^{243}+D_*^{729}-xD_*^{2187}-D_*^{6561}-x t^{153u}.
$$
The constant contributions sum to zero. The first positive term
of $D_*$ enters uniquely at 243 times its offset. Therefore an
improvement requires that term to be $+t^{17u/27}$.

More explicitly, let the whole cut prefix be Q followed by digits
k,l and then `21`, where Q is a tie of scale $m=u/3\ge9$ and
k its second sign. In stripped coordinates at Q put $Y=B_Q-kA_Q^2$.
By the [pair formula](../realize/README.md#two-unit-steps),
$t^u D_*=Y^3+l t^{4m}Y^4+O(t^{6m})$.
Thus $\operatorname{ord}Y\ge m$, and improvement requires
$$
 Y=\eta t^m+t^{44m/27}+\text{higher terms}
$$
for some trit $\eta$. Here a fractional index makes improvement
impossible. In particular the **raw** discrepancy $k t^{4m}Y$
cannot have a noncube term strictly below $152m/27$.

This excludes all Q ending in their trigger at lengths
[11](../differential10/README.md), [13](../compose/README.md),
[15](../scale12/README.md), [17](../scale13/README.md),
[19](../cost16/README.md) and [21](../cost17/README.md),
with arbitrary initial zeros. Indeed their inclusive endpoints
1249, 3766, 11290, 33862, 101578 and 304726 are all below
$26m/5<152m/27$. The exclusion continues after any number of
further pairs each giving a tie ending in its trigger. If the
raw discrepancy has first noncube degree $h<26m/5$, the raw
second response has none before $17m/3-1$, so the first
response has first noncube degree $h-2m$. The [differential
identity](../differential10/README.md) gives $h+10m$ at the next
tie, below both $47m/3-1$ and $26(3m)/5$. This proves the
induction. In each case the exclusion is strict even for equality
at the record, since an earlier positive term is forced.

## Finite coverage

[scan.py](scan.py) considers every unit prefix without initial zeros
at the six lengths below, retaining second constant 1 and silence.
The last b slot vanishes by the pair recursion. The two middle
levels also agree row by row with the previous full tie scans.

| Prefix length | Final level | Silent | At record | Beyond |
|---:|---:|---:|---:|---:|
| 5 | 8 | 4 | 2 | 0 |
| 7 | 9 | 8 | 6 | 0 |
| 9 | 10 | 28 | 6 | 0 |
| 11 | 11 | 84 | 8 | 0 |
| 13 | 12 | 252 | 6 | 0 |
| 15 | 13 | 792 | 8 | 0 |

[scan.cpp](scan.cpp) reads D through $17p/27$ and C through
$17p/81$, rounding down. At lengths 5 and 7 use ghosts through
$6p-1$. Otherwise start four digits back at $v=p/9$ through
$7v-1$. Retain $3v$ stripped terms, then $5v$ after the first
pair. The second pair gives $11v$ first terms and $15v$ second
terms by the extended cube calculation of [cycle 15](../contact15/README.md#eight-fewer-digits).
At most eleven digits and two padding slots give packed bound
$2^{11}3^{28}<2^{128}$. Output gives matching prefixes, offsets,
normalized trits, three corrections and per-level histograms.
This is a bound on the specified families. Longer prefixes that
cannot be shortened this way and other suffixes remain open.

Run here with assertions enabled, Python 3.9+, C++17 and GMP.

~~~sh
set -eo pipefail
python3 -B identity.py
c++ -std=c++17 -O3 -pthread scan.cpp $(pkg-config --cflags --libs gmp) -o /tmp/c17scan
python3 -B scan.py /tmp/c17scan | diff -u expected.txt -
~~~
