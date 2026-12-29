# RR34 · Detecting and propagating a cubic relation

Base `72eb0503e02868741f122f7cd5a2b01b8895c60c` · [Lean source](../../../../lean/WittCarryAtlas/RR34.lean) · [RR33 square](../../rr33/formal/README.md)

The formal results concern the [RR33](../../rr33/README.md) commuting
square in degree three. Denote free multiplication by $\mu$, reduction
by $q$ and multiplication on $V\otimes M_2$ by $m$. A lift $t$ of
$xvg$ can be written either $x\otimes vg$ or $v\otimes xg$ before
reduction. The two lifts have the same free product. The subspace of
old cubics is $\mu(\ker q)$.

## Independent relation

For variables indexed by I and degree-one generators by G, take
ordered coordinates $(i,j,g)$ on the free source. Assume every
element z of $\ker\mu$ satisfies $\operatorname{flip}(z)=-z$.
Indeed in the polynomial interpretation the coefficient of each
off-diagonal monomial is the sum of the two orders, and each diagonal
coefficient vanishes in the kernel.

Let d be a ternary linear functional on the reduced source. The
theorem `symmetric` extends equality of $dq$ on opposite ordered
basis elements to invariance under flipping every vector. The proof
uses a finite covering list of coordinates, allowing repetitions.
On $\ker\mu$, this gives $dq(z)=-dq(z)$, hence zero in characteristic
three. Thus `annihilate` kills every projected boundary. If $mq(t)=0$
and $dq(t)\ne0$, theorem `independent` proves that the class of
$\mu(t)$ in the RR33 quotient differs from the zero class.

## Propagation from quadratics

In the [66-parent certificate](../bounds/README.md) absorb scalars by
$i'=-Ai$, $D'=(1-A)D$ and $j'=-kj$, with k the shifted equal-chart
ratio $v/x$. The identities needed in degree two are

$$
xg=Zi'-D'h,\qquad vi'=0,\qquad vh=Zj',\qquad D'j'=0.
$$

Apply `propagate` to the six lifts
$v\otimes xg,v\otimes Zi',v\otimes D'h,Z\otimes vi',
D'\otimes Zj',Z\otimes D'j'$. Free commutation identifies the
second product with the fourth and the fifth with the sixth.
Equality after reduction permits replacement modulo old cubics.
The conclusion is $xvg\in\mu(\ker q)$, including when a primed
coefficient vanishes.

Lean checks both conditional implications. Identifying the polynomial
square, constructing the functional and checking the actual carry
identities and profile counts remain outside these theorems.

## Replay from repository root

```sh
(
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/WittCarryAtlas"
export LEAN_PATH="$tmp"
for mod in RR21 RR32 RR33; do
  lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
done
lean WittCarryAtlas/RR34.lean
)
```
