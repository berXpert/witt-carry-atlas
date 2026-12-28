# D4 · Which contact readings survive after a shift loses precision?

[Forecast](prediction.md) · [K3](../../contact-class/k3/README.md) · [D3](../orbit3/README.md) · [Replay](check.py) · [Output](expected.txt)

**The first unsafe shift is too pessimistic for both eleven-unit
controls.** Its error starts at relative degree 431. After fixing
the first projected measurement to a monomial, the first coefficient
of the second that can change is at 440 or 437. A formal two-term
example really does move at 431.

The following gives a finite decision procedure for joint tangent
equivalence including all slots beyond such a cutoff. Its correctness
is linear algebra and finite group theory. Applying it to the two
histories uses the word equations. Deciding equivalence of supplied
jets does not prove that depth factors through the orbit on all words.

## 1. Fixing the first jet

Use ternary jets modulo cubes, with exclusive cuts. Write the first
nonzero projected terms of E and H as $a t^i$ and $b t^j$. The
exponents i,j are prime to three. Tangent parameters have form
$f=tU$, $U(0)=1$. Keep the lengths $n_E,n_H$ after removing the
leading monomials, and put $n=\max(n_E,n_H)$. All actions factor
through U modulo $t^n$. Representatives with cube coefficients set
to zero may be used at every step because substitution preserves cubes.

Normalize E to $at^i$. Indeed in the other direction the principal
unit $E/(at^i)$ has a unique ith root to the needed precision.
The group exponent divides any power of three at least n, so one
can raise to the inverse of i modulo that power. Extend a short
root arbitrarily and apply the inverse substitution to both entries.
The code inverts the resulting unit triangular matrix on H.
The remaining choices are exactly the stabilizer of the normalized E.

In that stabilizer the only free coefficients of $U^i-1$ are at
$$
 S=\{1\le d<n:\ d\ge n_E\ \text{or}\ 3\mid i+d\}.
$$
This follows by inspecting each coefficient of $t^iU^i$.
There are $3^{|S|}$ elements. For each such d take a generator
$g_d=t(1+t^d)^{1/i}$. Its first difference from t is at relative
degree d with nonzero coefficient. These generators suffice.
In a fixed order, products with exponents 0,1,2 are all distinct.
The earliest differing exponent can be read at its own relative
degree after cancelling common lower factors, since coefficients
at the first changed degree add under tangent composition.
This counts the whole stabilizer. The same argument works with
any one generator per distinct leading degree in a subgroup of
the corresponding size.

## 2. A complete test by successive readings

Process the projected H slots from low to high, keeping the
subgroup G preserving the prefix already chosen. A slot k defines
a map from G to the additive ternary field,
$$
 \delta_k(g)=[t^k]\big(H(g)-H\big).
$$
Use only noncube k. This is a homomorphism because the action is
unit triangular and every earlier projected coordinate is fixed.
It depends only on the prefix strictly below k. The coefficient
reading here is the [D1 polar probe](../README.md) applied to a
difference. It tests extension on the actual stabilizer of that
prefix instead of on every vector of a linear tail.

* If all generator values vanish, retain the coefficient. It is
  forced on that prefix.
* Otherwise every trit can occur. Choose a moving generator p with
  **largest** leading degree among those moving the slot. Apply
  the power of p that makes the coefficient zero. For each other
  moving generator g compose its action with the power
  $-\delta_k(g)/\delta_k(p)$ of p. Drop p.

The corrected generators lie in the kernel and retain their old
leading degrees, since p starts later than every generator it
corrects. The remaining list has exactly one fewer member. Its
products count the kernel because the image has order three.
This reasoning is in the parameter group even when the code stores
only action matrices with a nontrivial kernel. No faithfulness or
commutativity assumption is required.

Induction gives the lexicographically least projected H in the
normalized orbit. Every prefix choice is attainable, and the kernel
just computed connects all attainable continuations of that choice.
Two inputs with the same cuts and leading data are jointly tangent
equivalent iff these final representatives agree. At each cut the
number of distinct H prefixes with E fixed is three to the number
of moving slots already processed. This counts choices of parameters,
not distinct word histories. With a zero E use the whole tangent
group, with generators $t(1+t^d)$ at all d. A zero H needs no
further test. For arbitrary linear term compare also after $t\mapsto-t$
on one pair. Fixed-coordinate equality remains a different question.

## 3. What happens at 431

Use $M=243$ with E below 1458 and H below 3888. Report offsets from
972 and 3402 respectively. In [K1 notation](../../contact-class/README.md)
$E=sB-A^2$, $H=g^5(g^2+E)+E^3$, $g=s(A+B)$.
Through this cut $H=A^5B+E^3$ since the next terms have order
at least $16M$. Indeed $g^2+E=sB-AB+B^2$ and any replacement
of A by B in the fifth power costs at least $2M$ further degrees.
This uses only A below $4M$ and B below $6M$.
The support gap puts E at or above $14M/3$, as required for
stripping H at $14M$.

The two K3 controls were supplied by the contact track and rechecked
from direct integer ghosts. Both have $(x,s)=(2,1)$ and both
projected heads are (296,2) in offsets. Thus $i=1268$, $j=3698$,
$n_E=n_H=190$. The first residual $[H]-t^{2430}[E]$ begins at
(404,1). Further subtracting $2t^{2538}[E]$ gives the third slot
below. Its 27-degree guarantee ends at $404+27=431$.
The third slots already distinguish the two histories even if
orientation is forgotten, since the shifts are even and the degrees
differ. In the table h is absolute unprojected depth.

| History | h | Third slot | First motion with E fixed | Moving slots | Remaining free trits |
|---|---:|---|---:|---:|---:|
| 12111222122 | 3636 | (428,1) | 440 | 6 | 57 |
| 12121212212 | 3618 | (422,1) | 437 | 15 | 48 |

For $f=t+t^2$ the discrepancy between substituting after the 2538
shift and shifting after substitution really starts at (431,2).
However, subtract the third term as well, using shift 2562 or
2556 with the same multiplier 2. For $U=1+c t+\cdots$, the first
possible relative error of a shift $k=3^r m$ with $3\nmid m$
has coefficient $mc$ in $U^k-1$ at $3^r$. At 431 the combined
errors are therefore proportional to $(94+854)c$ or $(94+284)c$.
Both vanish. For the test f the combined shift error first occurs
at 434 or 440. This measures ordinary substitution of the shift
factors, without imposing the E stabilizer.

For a direct stabilizer check, write $U^i=1+B$ where B has support
in degrees $1\bmod 3$. On an H monomial of degree $i+k$ with
$3\mid k$, substitution multiplies by
$(1+B)(1+B^3)^{k/(3i)}$. The B summand disappears on projection
since $i=2\bmod 3$. Rational exponents use the same finite unit
inversion as above. In particular for the two normalized terms
at 404 and the third slot the effects at 431 again cancel.
The normalized supports, including the absence of intervening terms,
are in [the replay output](expected.txt). Keeping only the terms
at 296 and 404 removes this cancellation. The generator with
$U^i=1+t$ then moves 431. Thus a formal example reaches the
original bound without implying a third word with those data.

The group has 63 free trits before reading H. The algorithm gives
$3^6$ and $3^{15}$ distinct projected H jets respectively over the
normalized E. In particular the first row has its first pivot from
relative parameter degree 4, despite degree 1 being available.
The second row needs the generator corrections in §2. Two generators
can first move the same slot and still carry independent information
at later precision.

## Replay and limits

From the repository root with Python 3 and NumPy run

~~~sh
set -eo pipefail
cd research/chapter18/duality/orbit4
python3 -B check.py | diff -u expected.txt -
~~~

The replay checks all tangent parameters on eight small models
($n=8,9,10,11$, $i=1,2$, $j=i+3$), comparing the minimum and
orbit size at every cut. On both eleven-unit controls it checks
the minimum and pivot degrees again after one common wild tangent
change. It uses exact integer convolution with trits reduced after
each multiplication and 64-bit sums of at most 486 products of
trits per entry. [K3's sample](../../contact-class/k3/README.md)
is separate. D4 did not repeat or enlarge its census. Neither the
finite results nor this decision procedure settle the unrestricted
tangent recovery question.
