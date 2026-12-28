# Simultaneous midpoint and sparse jets

Base e6419552126ddee2522d81a361bdd2993674d310.

Freeze before enumeration. Take both coefficients at the exact
midpoints (absolute degrees 3M and 5M, M a power of three).
I expect the two-block construction usually kills the whole
midpoint vector, since a repeated two-pair diagonal step is
singular at slot variable one. Instead fix the first digit
of each pair to the first leading sign. Three-pair loops
then have invertible midpoint matrices, with variable last
digits giving opposite shears. I predict full sparse coverage
in this restricted system at compatible lengths, and independent
control of any nonzero midpoint from a nonzero seed.
A zero seed should remain zero. For checks use direct ghosts
through degree five for the initial zero orbit, through 45 for
two subsequent pairs, and small sparse widths one to three.
