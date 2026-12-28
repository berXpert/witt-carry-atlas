# Sixteenth endpoint forecast

Base e3e891459c6ff0aee17ff70e0726c35a382574c0.
I expect 161941764406 to be sharp and every preceding
exception to resolve at depth one on its matching extension.
I expect at least one path to need a first nonlinear term.

## Stopping rule and precision before enumeration

Stop at the first zero second constant in the reverse pairs
whenever the sparse first multiplier has a positive hit
below its midpoint. If it has none in the tested slots,
retain the midpoint test at this first delayed pair. Otherwise
use the first nonzero constant in the derivative descent.
A zero second sign gives h(v) at least 3b+h(P), while
h(u)=b+h(P), so any first multiplier below 2b suffices.
For the most recent prior path, the old descent failed with
the second trit still nonzero only until its own first delayed
pair. Test whether its new extension stops immediately.

Use the composed-error bound from level 21. For input degree n
each multiplier of first and second errors has lower cut n/6,
n/2 respectively, multiplied by three to the first surviving
Frobenius power. At row 15 start with 410 (729 after loss)
and 729. On the plus side use the linear bound up to exclusive
59049 and try the first missing term at the exact cutoff.
When a unique route of least degree exists, the necessary
correction is the input error at its first possible degree times
the first surviving coefficient of its composed multiplier.
For a tie sum these products. At an output first boundary
n/6 the quadratic term is -b(t^2+za u^2), at the second n/2
it is -a u^2+b z^4, with the preceding notation.
For the derivative side cap at 3^14 / 3^depth, since its
smallest midpoint is 3^15 / 3^depth. Use signed 64-bit
global indices. No bound is claimed past a silent boundary.
