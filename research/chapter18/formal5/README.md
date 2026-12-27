# Cycle 5 · Initial tie transfer through both witness orders

[Lean module](../../../lean/WittCarryAtlas/Binomial/Transfer18.lean) · [Audit](Audit.lean) · [Directed suffix](../next/README.md) · [Cycle 5 questions](../ROADMAP.md)

Base `ae86302543d980a95cfce6f4533d59d9aa9d82b0`. Lean 4.30.0.

**The interval reaches the stronger witness.** The transfer decides
every exact order strictly below $27D$. At $D=27$ it reads the tie
through degree 1214, and the witness needs degree 1212.

| $D$ | Tested excess | Equivalent order at the initial tie | First unverified tie index |
|---|---:|---:|---:|
| 9 | 240 | 402 | 405 |
| 27 | 726 | 1212 | 1215 |

## Inputs and scope

The inputs are polynomials over $\mathbb F_3$. In the notation of
[18.12](../next/README.md#a-criterion-at-the-original-tie), take
$g=A(T0)$ and $E=B(T)-A(T)^2$ in normalized signs. Use polynomial
representatives $U,V$ of $X/g^{36},-Y/g^{39}$ to the precisions
below. Here $X,Y$ refer to the intermediate responses in 18.12.
The variables in Lean are $g,e,u,v$. Write $O(q)$ for order at least
$qD$. The five hypotheses are

$$
\operatorname{ord} g=6D,\quad U=1+O(18),\quad V=1+O(6),
$$
$$
U=1-g^3+g^4+g^2E+O(27),\qquad
gV=g-g^2-E+O(15).
$$

The last equation clears the denominator in the approximation to $V$.
No reciprocal series is required. The directed-word argument supplies
these hypotheses in the tie regime of interest. Establishing them
from the digits and relating the comparison to the final signed
Witt response are external steps. The Lean corollaries at 9 and 27
are equivalences, with no assumption that the measured input rows
have already been certified.

## The transfer

Set $R=U^{26}-V^{24}$ and $H=E^3+g^7+g^5E$. The identity
$a^n+a-2=(a^{n+1}-1)-(a-1)(a^n-1)$ for $n=26,8$ gives a quadratic
error because $n+1$ is a power of three. Applying it to the two
windows gives

$$
U^{26}=1+g^3-g^4-g^2E+O(27),\qquad
g^3V^{24}=g^3+g^6+E^3+O(45).
$$

Hence $g^3R+H=O(45)$. The order of $g^3$ shifts every comparison
by $18D$. For $h<27D$, order $h$ of $R$ is equivalent to order
$18D+h$ of $H$, and the first coefficient of $H$ is the first
coefficient of $R$ multiplied by $-[t^{6D}]g$. Silence up to the
cutoff only gives a lower bound there.

For $D>0$, $J=\operatorname{ord} R$ finite and $d=1134D$, the
earlier threshold $J>26D$ is equivalent to vanishing through
$44D$ inclusive. The stronger test is

$$
5103J>121d\quad\Longleftrightarrow\quad
[t^i]H=0\ \text{for every }0\le i\le18D+\lfloor242D/9\rfloor .
$$

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Transfer18
lake env lean ../research/chapter18/formal5/Audit.lean
```

The import is `WittCarryAtlas.Binomial.Scaled18`. All declarations
below live in `WittCarryAtlas.Binomial.Transfer18.Windows`.

- `left_power`, `right_power`, `transfer` establish the three windows.
- `shift`, `exact_iff`, `coefficient` handle lower bounds, exact indices
  and signs.
- `initial_test`, `scaled_iff`, `nine`, `twenty_seven` give the two
  thresholds and the witness specializations.

The build passed. All ten declarations reported exactly
`[propext, Classical.choice, Quot.sound]`.
