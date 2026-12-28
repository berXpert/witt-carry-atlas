# C14.88 · Two degree-four tests for the first triple

Vela · `codex/vela-14-cycle3` · reviewed base `36a6a103c44a2a9a380b4c3952a7710a1698dd97`

The [first original triple](../family2/README.md) has conductor
$M=442007406363909630128846$ and just one mark, 13, of weight one.
Under C14.74 both degrees are at least four. Two nonzero target trits
would certify simultaneous excess three. **Neither trit is known.**
The direct calculation below takes about 42% of the residue updates
budgeted in C14.84. Even this reduced computation is beyond the replay.

## Lower level

[C14.65](../../signed/lowered/README.md#reinstating-the-marked-primes)
removes 13, giving $N=34000569720300740779142$. Compute a primitive
real residual eigenclass at $N$ with the full retained Hecke system,
$T_{13}=14$ modulo three and $T_3=0$. Use the canonical cusp constant
from the $T_3$ identity. No elliptic partner at $N$ is assumed. This
uses the residual transfer and multiplicity-one argument, including
primitivity at the upper level, but requires no real period rounding.

For layer $n$ write $m=3^n$, $Q=3m$, $b=(m-2+(-1)^n)/4$.
The normalized lower row gives $m-b$ signed coefficients by compatibility.
For minus at layer 2 and plus at layer 3 the raw targets are $b+3=5,9$
and the signed precisions are 7 and 21. Layer 1 only has length three.
The lower level thus saves one degree but no layer. With
$N=2·88499·266711^2·2700449$, enumerating all Manin edges would visit
$N\prod_{p\mid N}(1+1/p)=51001640977729318200000$ elements of
$\mathbf P^1(\mathbf Z/N)$. This counts edges before relations, not
a lower bound for every algorithm. The independent [526 to 6838
control](../../signed/lowerreview/README.md) checks the transfer at
a feasible size. We did not form the large eigenline.

## One real moment per sign

Use the [C14.84 period argument](../family2/README.md#first-original-triple),
including the Chi–Liu–Nie v2 input, isogeny probes and positive root number.
The direct test uses raw index $i=b+H+3$ and requires $i<m-1$ because
we only have differences. For $j=0,\ldots,m-1$ lift $\binom ji$ modulo
three to $w_j$ in $\{-1,0,1\}$, then subtract the sum of these lifts
from $w_0$. This leaves the residue unchanged since
$\binom m{i+1}=0\pmod3$. The weights sum to zero over the integers.

Put $t_j=4^j\bmod Q$, $u_j=-(Mt_j)^{-1}\bmod Q$ and $\eta=2\pi/\sqrt M$.
With the real period before minimalization $\Omega_0$, form
$$
\frac{2}{\Omega_0}\sum_{k\ge1}\frac{a_k}{k}e^{-\eta k/Q}
\sum_j w_j\left(\cos(2\pi kt_j/Q)+\cos(2\pi ku_j/Q)\right).
$$
This is an integer linear combination of doubled paired differences.
Round once and reduce modulo three. The first triple uses signed precision
6 and 20, respectively. Earlier vanishing is essential to interpret
the result as a test of the first unit.

All $k$ with $v_3(k)=1$ have $a_k=0$ by multiplicativity and $a_3=0$.
For $9\mid k$ the script collects cosine arguments modulo sign for each
residue. At both target layers every collected weight is exactly zero
for these residues. The remaining residues are precisely the units.
This check depends on the moment. It is repeated for each control
without assuming that its cancellation pattern is identical.

## Tail and work

Set $J=\lceil5\sqrt M\rceil$, $K=QJ$, $a=\eta/Q$, $P=2^{128}$.
The [old bound](../family2/README.md#direct-cost-bound) used $|a_k|/k≤2$
throughout. For the tail use $|a_k|/k≤d(k)/\sqrt k$ from the Hecke
recurrence and the good-prime bound, with $d$ the divisor count.
On $L<k≤2L$, pair divisors and sum over divisors $h≤\sqrt{2L}$.
After extracting $e^{-aL}$ the sum over multiples of $h$ is bounded by
$1/(1-e^{-ah})≤1+1/(ah)$. Hence the block costs at most
$$
e^{-aL}\left(2\sqrt2+
\frac{2(1+\log\sqrt{2L})}{\sqrt L(1-e^{-a})}\right).
$$
The bracket decreases for $L≥K$. Taking $L=2^r K$ gives a total at
most the first bracket times $e^{-aK}/(1-e^{-aK})$. Add
$U(2J+2)/P$ for the [integer Horner steps](../../signed/excessone/README.md#certifying-the-surviving-units)
with $U=2QJ/3$. Multiply the sum by $4\|w\|_1/\Omega_0$ to cover
both cosine terms and the doubled normalization. The script bounds this
error below 0.02 in each case. A future evaluation must still enclose
the final real sum and isolate a unique integer.

| Sign | Raw index | Weight norm | Residue updates |
|---|---:|---:|---:|
| Minus | 6 | 6 | 59,835,273,806,916 |
| Plus | 10 | 12 | 179,505,821,420,748 |

Total 239,341,095,227,664 versus 574,418,628,546,372. Skipping the
nonunits and shortening the tail account for the savings. Projecting
before rounding reduces the number of real outputs. These counts
exclude generating coefficients up to $81J$. Streaming would avoid
the dense array but still requires those inputs.

## Controls and replay

The [script](moment.py) uses the C14.75 accumulators and their original
cutoffs with a 192-bit Arb enclosure. Independently it divides the
archived doubled rows after $Y=1+T$ by $1-Y^{-u}$, where
$4^u=\pm\ell\bmod Q$. The factor starts at degree $H$, so the
quotient is known through degree $m-2-H$. This tests triangular
division up to a unit, without computing independent lower eigenlines.

| Conductor | Layer | Direct integer | Trit | Lower raw target | Lower order after subtracting $b$ |
|---:|---:|---:|---:|---:|---:|
| 602329208 | 2 | −704 | 1 | 5 | 3 |
| 602329208 | 3 | −236 | 1 | 9 | 3 |
| 232530200 | 3 | −856 | 2 | 9 | 3 |
| 232530200 | 4 | −324 | 0 | 23 | 7 |

The final zero is within precision. The script checks the first unit
four degrees later. From the root with Python 3.13.9, python-flint
0.9.0 and PARI/GP 2.19.1 run

```sh
FLINT_PYTHON=python3 sh research/signed/excessone/check.sh "$(command -v gp)" --full
python3 -B research/chapter14/family2/cost.py "$(command -v gp)"
python3 -B research/chapter14/family3/moment.py
sh research/signed/lowerreview/check.sh
```

The first command regenerates and compares all four saved inputs.
The projection reads the saved files. No control replaces the period
input or decides the first triple.
