# RR7 review · Seven cancellations and a missing sign

Base `e02749d102b709394038424bce61d38ccfeb5df5` ·
[Forecast and budget](../forecast.md) `5b6d291` ·
[Independent calculation](check.py) · [Output](expected.txt)

On the [56 silent inputs](../../rr5/ghost/README.md), A determines
depth through offset 225 without supplied signs. Supplying s gives
the observed head through offset 503. Without s, even the **entire
formal A series up to tangent change of parameter** can fail to
determine the leading coefficient. In contrast B through offset 57
already suffices for the head with no sign input.

Here $U=A(f)$ with $f=\delta t+O(t^2)$ invertible over $\mathbf F_3$.
Offsets in U start at 6561. The coefficient of a head of degree h
is reported in the observed parameter, including the factor $\delta^h$.

## Decoder without a branch search

Read $x=U_{4374}$ and take the first applicable case. The sparse
coefficients below 6561 are fixed under all parameter changes by
their even powers and Frobenius gaps.

* If $U_{5832}\ne0$, return $(32808,1)$. Otherwise if
  $U_{6480}\ne0$, return $(32814,1)$.
* If $U_{6561}\ne0$, the depth is 32805. Here $s=-x$ if
  $U_{6570}\ne0$ and $s=x$ otherwise. Return coefficient $sU_{6561}$.
  Indeed the three earlier exponents 4374, 6318, 6534 all carry x.
  Their shifts into 6561 cancel since $2+26+242=0\pmod3$,
  leaving $U_{6561}=\delta A_{6561}$. No earlier term can reach
  6570, an even degree. This sign test only applies on the odd branch.
* On the remaining 32 histories let $R=U$. For each $m=2,\ldots,8$
  in increasing order update
  $$
  c=x[t^{6534+27m}]R,\qquad R\leftarrow R(t(1+c t^m)).
  $$
  Set $Y=[t^{6786}]R$ and $Z=U_{7064}$. Then
  $$
  h=\begin{cases}32856&Y=x,\\32832&Y\ne x,\end{cases}
  \qquad L_{\rm obs}=-s\big(Y+(1-Y^2)Z\big).
  $$
  The depth rule needs only Y. Read Z from U directly. Its exponent is
  the first one prime to three and is even, hence its coefficient is
  invariant. The trit rule needs the supplied s in this last case.

## Why the cancellations work

Write $q(i)=3^{v_3(i)}$. Under $t\mapsto t(1+c t^m)$, a term at i
first changes at $i+q(i)m$ if c is nonzero. The multiplier on its
coefficient is $(i/q(i))c$. On each of the 32 inputs the only powers
below 6588 are 4374, 6318 and 6534. Through 6713 all powers are
divisible by 27, through 7063 all are divisible by nine, and the
coefficient at 6714 is $-x$. The divisibility bounds persist after
substitution by Frobenius. The terms at 6534 and 6714 are fixed as
they are even and earlier powers have no increments reaching them.

For $2\le m\le8$ the unique first change occurs at $6534+27m$ with
multiplier $242c=-c$. Thus the displayed updates kill those seven
positions successively. At $m=9$ only degree 6777 can change through
6786, and at $m\ge10$ none of this jet can change.

Any invertible substitution factors through a given precision into
the linear change followed by elementary changes of increasing m.
Indeed the factor at m adjusts just the next free coefficient of the
substitution with a unit multiplier. For any transformed input after
the seven cancellations, once the orientation and the $m=1$ choice
are fixed, the factors at 2 through 8 are forced by those seven
zero coefficients. It remains to test only six choices per original
word to prove independence of Y. The replay does this and verifies
the formulas against the RR5 heads. This uses six paths per word
under the million-state budget.

## Eight formal collisions

For each of the 32 inputs, $i=7064$ is the first exponent prime to
three. For $m\ge44$ the unique first change occurs at $7064+m$.
Indeed all earlier terms have change degree at least $6714+9m$ or
$6534+27m$, except for the two lower terms whose changes start at
$4374+2187m$ and $6318+243m$. Each bound strictly exceeds $7064+m$.
The coefficient of c is $7064 Z\ne0$ in the field.

Consequently any two of these series agreeing through 7107 are
formally tangent-equivalent. Start at m = 44, choose c to match the
coefficient at 7108 and proceed one degree at a time. Each step fixes
all earlier coefficients. The substitutions converge coefficientwise
to a series with linear coefficient one. This argument uses no
assumption on unknown tails.

The fresh ghosts give eight pairs with equal raw A through 7107 and
opposite s and L, including `212112121111122` and `212112121111211`
at depth 32856. Each pair even agrees within the same orientation
after lifting to all orders. The obstruction concerns a single input
in an unknown parameter. Two different word-coordinate polynomials
need not be literally equal.

For comparison, in [the B-only calculation](../../rr6/review/README.md)
the sparse coefficient at 8748 supplies s. A shift affecting offset
27 also affects offset 57 through the nonzero term at 51. Subtracting
that shift yields an invariant before the first analogous A term
at offset 153. The factor at offset 503 on A enables the tail
matching above, so extending the A jet arbitrarily cannot universally
replace the sign information.

## Reproduction

From this directory with Python 3, C++17, pkg-config and GMP run

~~~sh
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" | diff -u expected.txt -
~~~

The script takes the 56 silent words and their graph labels from RR5,
recomputes both parents with the integer engine and checks both decoders.
It retains A through 7107 and B through 10992 inclusive. The head
labels are external inputs. The formal tail argument depends only on
the verified support, whereas the decoder tables use the finite census.
