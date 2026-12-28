# Cycle 40 · Terminal propagation and one reverse step

Base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41` on
`codex/lean-18-reverse40`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Reverse40.lean)
checks local statements from [Paper II §§31–32](../synthetic2/README.md#31-a-single-moving-slot-remembers-an-offset).

## Forward step

For sparse slot polynomials A,B, normalized first letter p, second
multiplier a and arbitrary affine corrections c,d, the model uses

$$
 A'=A+x(p(1+a)A+aB+c),\qquad B'=B+pA+d.
$$

For $n>0$, `propagate` assumes A vanishes above n, B from n onward
and $A_n=\ell(v-u)$. It proves these conditions at $n+1$ with
u,v both multiplied by $p(1+a)$, and $B'_n=pA_n$.
This includes the zero multiplier. Under survival take
$a=e(w)=[w\ne0]$ at destination w. Then `adjacent` gives
$B'_n=r(w)A'_{n+1}$ with $r(0)=1$ and $r(\pm1)=-1$.

## Reversed windows

`Rev` reads coefficients from the high end, padding to the declared
slot. Use T for the reversed variable. `windows` derives the reversed
matrix equations modulo $T^n$ from input and output reversals at
widths n and $n+1$ and vanishing of the two input slots at $n+1$.
Affine corrections at ordinary slots zero and one cannot enter.
`of_windows` cross-multiplies the ratio readings, using a nonzero
constant in reversed A. The resulting `Step` is

$$
 (T+p(1+e(w))+e(w)R)Y \equiv T(p+R) \pmod{T^n},
$$

with R the old ratio and Y the new one. `ratio_head` derives
$R_0=0,R_1=r(z)$ from the terminal and adjacent readings.
For $p\ne0$, $w=z-p$ and at least three coefficients, `read` proves
$Y_0=0,Y_1=r(w),Y_2=p(r(z)-1)$. The decoder returns $Y_2$ if
nonzero and $-w$ otherwise.

## Exact inverse precision

`inverse` gives the inverse cross-product and `loss` proves that
$T-e(w)Y$ has order exactly one. For two legal steps with the same
destination, each valid modulo $T^{k+1}$ with $k\ge2$,
`single_reverse` proves the equivalence

$$
 Y\equiv Y'\pmod{T^{k+1}}
 \iff p=p',\quad z=z',\quad R\equiv R'\pmod{T^k}.
$$

Thus one reverse step loses one coefficient. For a sparse step at
input width n use $k+1\le n$. This is a local comparison of supplied
ratio representatives. It assumes the survival rule, unit denominator
and the indicated head coefficients. It does not treat diagonal
offsets with vanishing terminal coefficient, certify the five-unit
seed identities or derive the word-to-polynomial action. The arithmetic
seed check, multi-step graph witnesses and distributional results
remain separate.

## Replay

From the repository root with pinned Lean dependencies installed, run

```sh
cd lean
lake build WittCarryAtlas.Binomial.Reverse40
lake env lean ../research/chapter18/formal40/Audit.lean
```

The targeted build passed. The [audit](Audit.lean) checked 24 declarations.
All axiom dependencies lie within `propext`, `Classical.choice` and
`Quot.sound`.
