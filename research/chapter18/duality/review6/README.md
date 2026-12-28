# D6 · Fifteen units with arbitrary initial zeros

Base `7cdce93296cfdcdda6d155769062822e25d3fe10` · [Forecast](prediction.md)
`a532472` · [Replay](replay.py) · [D5](../orbit5/README.md)

**The D5 depth threshold 3933 holds for arbitrary zero runs.**
Use all fifteen-unit ties with negative silence at the K1 entrance,
$M=2187$, even without retaining x,s. Read E,H modulo cubes in a common parameter,
allowing either sign. Offsets below refer to origins $4M,14M$,
respectively. This is a research proof using the cited windows and
a finite check. It concerns neither interior zeros nor a uniform
decoder across lengths.

## Decision rule

The first surviving E offset i gives the following depth offset
$r=\operatorname{ord}H-15M$.

| i | 2350 | 2674 | 2728 | 2690 |
|---|---|---|---|---|
| r | 0 | 3 | 9 | use the two tests below |

At 2690 recover $sx$ as the negative ratio of the leading H and E
coefficients. This works because the residual below has order
3662, and the shifts by the origins are even. Form $R=[H]+sx t^{10M}[E]$. Normalize E to its leading
monomial by a tangent substitution applied to both E and R.
In the resulting R, a nonzero coefficient at offset 3824 gives
r = 0. Otherwise a nonzero coefficient at 3932 gives r = 27,
and zero gives r = 51. This uses two slots **after** normalization.
In particular the rule does not claim two linear probes on the
original measurements.

The shift is natural by D5 since $2690+M>3933$ and $10M$ is even.
R starts at 3662. The [D5 residue calculation](../orbit5/normalize.py)
therefore needs just 271 terms of E from its head, through offset 2960.
The replay checks every distinct normalized vector against the full
[D5 stabilizer generator test](../orbit5/prefix.py) through this
length. No generator moves any retained coefficient. Both tested
offsets and the E head are even, so reversal preserves the rule.
Here is a direct check of the stabilizer calculation. In the 271
slots above the R head write v for the normalized coefficients.
The seven vectors are supported on $0,162,216,270$. For a D5
generator of step d, necessarily $d=1\bmod 3$, the three relevant
exponents $(34280+k)/11438$ at $k=0,162,216$ are respectively
487, 325 and 28 modulo 729. By Frobenius these are
$1+2\cdot243,1+81+243,1+27$. The terms using the digit at
one are discarded as cubes. The only possible remaining change
is at 243 for $d=1$, with coefficient $2v_0+v_{162}+v_{216}$.
The generator check verifies that this vanishes on every vector.
Thus no backtracking over an orbit is required.

The [D5 sharp pair](../orbit5/README.md#5-why-the-thresholds-are-sharp)
is included at zero zeros. Its normalized vectors agree before 3932
and differ there. D5's extension argument makes the two absolute
cuts 12681 and 34551 individually necessary.

## Reduction to degree 692

Strip the responses at scale m by $2m,4m$, calling them a,b.
For pair p,q write $Y=b-pa^2$ and use the following approximation:
$$
 a'=a^3+t^{2m}(pa^4-qY^2)+t^{4m}a^5,
 \qquad b'=Y^3+qt^{4m}Y^4.
$$
It is exact below $6m$ by [the pair windows](../../realize/README.md).
We need two small extensions, for which the following observation
is essential. Through **exclusive** $6m+45$ at m = 81 or 243 the
errors are cubes supported at or above $6m$. Indeed use the
[uniform auxiliary window](../../delay15/README.md#uniform-auxiliary-window)
with $d=2m$ and the [exact unit update](../../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean).
The auxiliary corrections are 27th powers of orders at least
$12m,18m$ before stripping, and the omitted auxiliary errors begin
at $40m/3,20m$. In the first update the mixed terms
$pA^2B^2-A^4B$ start at $12m$ and have only their constant after
stripping that power for 45 terms, by the gap $2m/3\ge54$.
Seventh and higher powers start at $14m$. In the second update
the fifth power and both mixed terms start at least at $20m$.
All shifts preserve cubes.

1. Read 369 terms of both stripped responses at nine units. The
   last raw B degree is $324+368=692$. Compute 531 terms at eleven
   units by the approximation. This needs exactly $531-162=369$
   terms or fewer in each product, with only 177 for the cubes.
   Errors through this cut are cubes starting at 486.
2. At thirteen units write D,T for the stripped responses. Compute
   D below 1017 and T below 1503. For T use $Y^3+t^{972}qY^4$,
   requiring 501 and 531 terms of Y. Errors from step 1 in Y
   are cubes starting at 486 through degree 530, since factors
   multiplying them are constant for the next 45 slots. Hence
   the T error is a cube starting at 1458 below 1503. In D the
   analogous error starts at 972 and is a cube below 1017. These
   assertions include the auxiliary corrections just described.
3. Pad the approximate D by zeros to 1503. Use the last pair p,q
   to compute a,b below 2961 at fifteen units. All unprojected
   coefficients below 2430 are correct. Indeed a cube of a D error
   starts at 2916 and the other D dependence shifts by at least 1458.
   The [D5 graph formula](../orbit5/README.md#precision-audit)
   therefore computes the true raw depth, as every hit is below
   2239 and the shifted cube needs only earlier E terms there.

For a last pair with $1+qs\ne0$ the replay finds i = 2350, within
that exact range. Otherwise put $F=pD^4-q(T-pD^2)^2$.
Its D derivative vanishes at the constant inputs because
$1+qs=0$. The derivative thus starts at 486 by the gap, and is
supported on cube slots below 531 by [sparse support](../../support/README.md).
Consequently the F error below 1503 consists only of cubes at or
above 1458. The unknown D tail from 1017 cannot enter, quadratic
errors start at 1944, and the T error is multiplied by a series
constant for 45 slots. In a this gives only cube errors from 2916
below 2961, including the direct cube. In b no error enters that
window. Squaring a preserves the stated error because its initial
gap exceeds 45. Thus the projected E prefix used above is exact.

Finally for i = 2690, modulo cubes below 3933 the stripped R is
$$
 [a^5b+sx(sb-a^2)] = [x(a^2+1)(b-s)]
 = [-xqs t^{2916}Y],\qquad Y=T-pD^2 .
$$
Indeed $a^3=x$ there by the gap. The noncube part of b first
occurs no earlier than 2916 by the last update, so that
of $a^2$ starts at 2690. Multiplying the positive tail of $a^2$
by $b-s$ therefore gives only cubes since $2690+1458>3933$.
The last equality uses $Y^3=s$ below 1017. The Y error below
1017 consists of cubes starting at 972. No full high jet was
reconstructed. This is why the nine-unit cutoff suffices.

## Replay

Run `python3 -B replay.py` here with Python 3, NumPy and C++17.
The sparse negative test gives 56 strings independently of the
zero count. At degree 692 the [complete finite rows](../../../../exploration/finite-coverage.md#exact-finite-rows)
coincide after 341 and 342 initial zeros. Determinism covers every
longer run. The [test output](expected.txt) covers all 342 representatives and all 56 strings.
In fixed word coordinates the script also compares projected E
prefixes with x,s. In the difficult group the same information
is available from projected H through 2960 because R is still zero.
The other groups are identified by the H head since the same
product calculation above gives zero R through the E head.
