# KJ6 · Optimal linear compression of the normalized quotient

Vela · base `f554ca67e66f7ef735916b2d9d37800f0129ecef` ·
[Population](population/README.md) · [Direct witnesses](review/README.md) ·
[Shared decoder](decoder/README.md) · [Lean](../../formal-kj6/README.md)

**Four fixed ternary linear readings are necessary and sufficient**
for either [KJ5](../kj5/README.md) pair. Three fail even for depth alone.
One matrix and lookup recover both depths and both H trits across settings.

| E positions | Quotient terms | Minimum readings | Minimum nonzero entries | Smallest maximum row size at four readings |
|---:|---:|---:|---:|---:|
| 6 | 120 | 4 | 11 | 3 |
| 4 | 123 | 4 | 13 | 4 |

Use the 245760 Cycle 39 parents and keep the supplied x,s,k,c.
The E head has degree 648+k and trit c. Pool k≥197 at (197,0).
The outputs for children $(-s,j)$ are ordered by j=1,2.
Apply the [KJ5 normalization](../kj5/decoder/README.md) to the
ordinary quotient $E'/A'=t^{324}T$ at length $\min(N,311-k)$.
Zero-pad the result and use the [four sums](decoder/README.md)
modulo three. Look up the four digits and supplied key in the
[combined table](decoder/shared.txt). At 25 of 45 keys the answer
is constant. The setting is needed during normalization only.
KJ4's raw common acquisition cut stays 311.

## Why three readings fail

Within a key, two words with different answers collide exactly
when their difference lies in the kernel. A common matrix must
therefore avoid all such differences across all keys. At k=191
both settings have 120 quotient terms after clipping. On just the
five axes 111,114,116,117,119 there are two certificates.

1. The [census](population/README.md) finds 101 forbidden directions
   out of 121. The other 20 contain no projective line. A three-row
   map would kill an entire plane of vectors on these axes.
2. The [independent review](review/README.md) uses 42 direct ghost
   parents and 84 children to witness 64 forbidden directions.
   The 378 pair differences of 28 auxiliary points all lie along
   those directions. A working matrix must give the points distinct
   codes, but three trits give only 27 codes. The auxiliary points
   need not themselves occur as normalized words.

In both arguments the differences vanish outside the five axes.
Thus adding arbitrary coefficients elsewhere cannot fix the collision.

[Lean](../../formal-kj6/README.md) checks the kernel criterion,
the explicit 28-point difference calculation, and the conditional
optimum. Realizing the 64 directions by parent conflicts and testing
the matrix against every conflict are separate computational checks.
The sparsity bounds also use finite replay.

[Checks](../../../../CHECKS.md#kj6-linear-readings) ·
[Roadmap](../../ROADMAP.md#kj6--linear-readings)
