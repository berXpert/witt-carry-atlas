# RR22 · Before testing offset 30

Base fee8567e9bb9b2456d43b4a3afbaf7ae5a05314f. Retain the RR5 silent
histories and the RR21 grid partition. Extend the raw integer ghost
cut to 6591 and 10965. Expect one new free ternary grid parameter
and no residual change by the strides at offsets 9, 18 and 27.
Check raw coefficients before freezing a numerical forecast. Test
both the ternary product guess and invariance of the ideal-sum quotient.

Budget 56 words for raw hypotheses, 100,000 symbolic candidates,
2,204,496 history and substitution trials in the independent census.
Freeze site counts, projection, multiplicities, descent, all local and
joint dimensions, defect and correction before constructing the image.
Check ranks directly through at least degree three. Use a separate
verification of the transition in higher degrees.

## After raw coefficient checks, before census

Freeze the following transition. For every old grid point append
(U30,V30)=(-a,a) with a any trit and retain the old multiplicity
on each lift. Append only (0,0) on the residual, tripling multiplicity.
The new ideal-sum quotient is the old one by specializing a to zero.
Thus D30=D27 and E30=(t+t²)D27. See forecast.txt for numerical claims.
