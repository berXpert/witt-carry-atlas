# KJ5 review · The quotient cannot replace the projected E prefix

Base `2a3fb9d85b97a0305ad905b4466570ab861bfaf9`.
Use the [KJ4 tangent action](../../kj4/population/README.md).
Supply x,s and the projected E head $(648+k,c)$. Measure the
projected E prefix from that head and the ordinary quotient
$E'/A'=t^{324}T$ separately, applying **one common tangent change**
to the two measurements. Lengths count positions including the
leading terms. Both windows end after at most $324-k$ terms.

## Lower bounds

[The first four certificates](expected.txt) have x=2,s=1,c=1.
For every source the children 21 and 22 give (6804,2) and (7128,2).
For every target they give (7128,1) and (6804,1). Thus even the
ordered depth pairs disagree.

| k | Source | Target | Equal E terms | Equal quotient terms |
|---:|---|---|---:|---:|
| 191 | `011111012212` | `011122012211` | 133 (full) | 119 |
| 188 | `12111012212` | `12111012211` | 5 | 122 |
| 190 | `21121012212` | `021121012211` | 3 | 134 (full) |
| 191 | `011111012212` | `011122012211` | 3 | 133 (full) |

The same k=191 pair gives two different lower bounds under different
substitutions. The first comparison excludes 119 quotient terms even
with full projected E. The last excludes three E terms even with all
available quotient coefficients. At k=188, lengths 5 and 122 still
fail together. Consequently any sufficient uniform pair must dominate
**(6,120)** or **(4,123)**. A common relative acquisition cut of 311
leaves 123 quotient terms at k=188 but only 120 at k=191. The distinction
between a uniform quotient length and a common acquisition cut matters.

The final five controls in the certificate check additional lower
bounds within individual sign and head classes. In order their
$(x,s,k,c)$ and matched lengths are

| x | s | k | c | E | Quotient |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 188 | 1 | 5 | 122 |
| 1 | 2 | 190 | 1 | 3 | 128 |
| 1 | 2 | 191 | 1 | 2 | 121 |
| 2 | 1 | 191 | 2 | 2 | 121 |
| 1 | 2 | 191 | 2 | 3 | 133 (full) |

## Verification

[quotient.py](quotient.py) obtains the three projected parent jets and
the two child hits per word via the [KJ2 ghost reader](../../kj2/review/README.md).
The inclusive response caps are 971 and 2915. The reported H and J
data are diagnostics inherited from that reader. Only projected E
and the separately acquired quotient are compared.

A digit string gives successive substitutions $t(1+a_i t^i)$ on
the right, starting at i=1. For the first row instead use the
[KJ4 fit](../../kj4/review/README.md) to full E with free coefficient
$U_1=2$ and other free coefficients zero. Each printed unit U lists
constant term first and defines the tangent map $tU(t)$. The script
expands the substituted E and discards cube degrees. For the
ordinary quotient it expands $U^{324}T(tU)$ after stripping 324.
Discarding cube terms here, or omitting the unit factor, would
change the comparison.

A second check differentiates the substituted projected E and A,
then cross-multiplies against target derivatives. All four stripped
derivatives have unit leading coefficients. The first nonzero
cross-product difference must occur at precisely the first quotient
mismatch, with both clipped at $324-k$. The script also checks the
entire transported quotient times its own denominator. No population
lookup enters the direct replay. Sufficiency requires the separate
population argument.

From the repository root with Bash, Python 3.9+, C++17, GMP and
pkg-config run

~~~sh
bash research/chapter18/knowledge-jet/kj5/review/replay.sh
~~~
