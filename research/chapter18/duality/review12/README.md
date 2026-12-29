# D12 · Seven output trits suffice

Base `f8682965edac8ab642cac62745936e7a855e812f`.
[Forecast](prediction.md) `3bf1dcf`. [Replay output](expected.txt).

**Seven is the minimum number of trits** for the 1,024 oriented
[D11](../review11/README.md) classes. Six trits have only 729
possible values. The following fixed linear maps attain seven, or
save input slots at the cost of one more output.

| Coefficients | Output trits | Slots in forms | Slots including orientation | Nonzero coefficients |
|---|---:|---:|---:|---:|
| [forms7.txt](forms7.txt) | 7 | 70 | 71 | 161 |
| [forms8.txt](forms8.txt) | 8 | 26 | 27 | 55 |

The eight-output witness improves D11's 113 slots in the forms.
Neither support size is claimed minimal. For comparison, D11 attains
ten outputs from ten slots by using coordinate readings and taking
the sign orbit of their tuple.

## Using the two maps

Keep [D10's](../review10/README.md) projected A and B jets in a
common parameter at absolute exclusive cuts 2915 and 4859.
Use D11's normalization with B slot 0 at absolute degree 4184.
After tangent reduction choose the orientation with slot 135 equal
to 2, negating odd slots when necessary. That decision requires
width 136. The maps need width 675, so orientation consumes no
extra precision. It does require a separate slot, omitted from
both coefficient files.

Write the oriented vector as x. Each line of the chosen file gives
a slot j and the row of trits $F_j$ in left-to-right output order.
Omitted rows are zero. Return the componentwise sum
$\sum_j x_j F_j$ modulo three. No suffix, sign labels, or initial
zero count enter this reading. Linearity applies to the oriented
coordinates. Normalizing the original jets still uses the D10
inputs, and the full procedure need not be linear in those jets.

## How the construction works

Instead of fixing several output coordinates first, assign all k
output coefficients at each slot together, working downwards. A
choice at slot j cannot change any difference that vanishes through
j. Use four reference vectors to make this observation apply to
the whole search.

In the lexicographically sorted D11 table take reference rows
901, 639, 131, 387 (zero based) in that order as a matrix B.
Match each vector x with the unique reference $B_w$ agreeing
at slots 0 and 144. The four pairs are (2,1), (2,0), (1,0),
(1,2). Each nonzero difference $d=x-B_w$ starts at a slot j
between 155 and 674. Grouping by j gives 89 groups of four rows
and 83 groups of eight. The remaining four rows are the references.

Choose four distinct tentative reference codes $O_w$ and reserve
them. For each group, in descending j, try a row $v$ for $F_j$.
The affected codes are
$$
  O_w + \sum_{l>j} d_l F_l + d_j v .
$$
Require them to be distinct from each other and all reserved codes.
Reserve them before moving to the next group. The search preferred
zero when feasible. Otherwise it favored candidates allowing more
subsequent rows to fit with zero further coefficients, breaking
ties by fewer nonzero trits. Restart with different tentative codes
if blocked. This is a heuristic, with success certified directly by
the two files.

One compatibility condition remains. The reference values must be
realizable up to a common translation. For $C=(1,-1,-1,1)$ the
reference matrix has columns $b_j$ satisfying $C b_j=0$ on columns j below 155 and
$C b_{155}=1$. Thus at the last group force
$$
 F_{155}=C\left(O-\sum_{l>155} b_l F_l\right)
$$
using outer products.
With $R=O-\sum_{l\ge155} b_l F_l$ one has
$CR=0$. Set $F_{144}=R_0-R_1$ and $F_0=R_1-R_2$ using reference
row indices. The four pairs displayed above show that these two
coefficients reproduce R up to a common translation, which leaves
all distinctions intact. This final correction uses no constant
orientation slot.

## Verification

Run `bash replay.sh` here with Python 3, NumPy, C++17, pkg-config
and GMP, or pass the absolute path of a completed D6 rows file.
The replay calls [D11 generation](../review11/generate.py), then
[check.py](check.py) tests both orientations, counts distinct codes
and checks the reference construction's grouping and compatibility
identities. It does not need to rerun a random search.

This finite certificate uses D10 and D11 for the interpretation of
the 1,024 rows as predictive classes of four thirteen-unit suffixes
with arbitrary initial zeros. Interior zeros, other families and
minimum support at seven or eight outputs remain outside the claim.
No Lean theorem is asserted.
