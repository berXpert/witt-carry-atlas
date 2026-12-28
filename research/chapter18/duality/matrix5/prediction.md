# D5 · Forecast before replay

Base `b760d5453bd9503b6c3511f47042190de7446653` on
`codex/astra-18-dual5`. Keep the [D4](../boundary4/README.md)
controls, cube omissions and 649 synchronized cuts unchanged.

Write u = t³. Strip t^2673 from the input corrections and t^4131
from their targets. Use the ordered basis t,t² over the cube ring.
D4 gives the two leading columns (2,1), (2,2) and their targets
(1,2), (1,1). Predict a unique common matrix on the full normalized
tails, with constant coefficient twice the identity and upper right
entry divisible by u. A single word should leave one series free
per row, with zero constant in the upper right.

Relative to D4's prefixed repaired scalar after stripping t^1458,
predict the common matrix first differs at u^245 by

    2 1
    1 0

on rows retained at that index. Thus the common matrix works through
N = 5022, beyond the shared scalar failure at 4867 and the individual
failures at 4868 (degrees). Expect transpose by reversed convolution
and transport by the substitution matrix of f,f² with cube substitution
and the factor (f/t)^1458. Test both signs and wild substitutions.
Transport the observations themselves, without assuming that a finite
span of monomial omissions is invariant.
