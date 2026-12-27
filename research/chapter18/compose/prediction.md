# Forecast for two consecutive unit pairs

Base `6263f188bccfc48646ea890db2fa3ec03599095c`. For scale
$M=3^j$ with $j\ge2$ retain the leading signs $x=A_{2M}$ and
$\beta=B_{4M}$, allowing zero for the second. Put $E=\beta B-A^2$.
I predict that appending units a,b acts on the class through
exclusive input precision $N\le17M/3-1$ by the cube multiplier
$a x(1+b(\beta-a))t^{10M}$ and shifts the precision to $N+10M$.
For two consecutive pairs the two coefficients should multiply
and the shifts should add. At depth 1458 the 50 wrong assignments
of the scaled short rule should all have zero class at 3733.
I expect sign data to be necessary for general composition, and
expect a cancellation in the first pair sometimes to hide a
nonzero term at the longer, tripled precision.
