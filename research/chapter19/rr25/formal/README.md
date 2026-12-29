# RR25 · Five observations detect the new linear class

Base `8d26ee916bb5d3e211b3650a6390351fcd10997d`.
The [Lean proof](../../../../lean/WittCarryAtlas/RR25.lean) uses
[RR21](../../rr21/formal/README.md) coefficient quotients and
[RR22](../../rr22/formal/README.md) projection, extension and subtraction.

## The five conditions

In degree one write the new coordinates as $A=U_{51}$ and
$B=U_{51}+V_{51}$. Fix $x=s=1$ and $U_{27}=0$. The
[carry charts](../carry/README.md) give five observations as follows.
Here $D=V_{27}-U_{27}$ and $w=V_0$.

| Point | D | w | A | B | Old affine reading |
|---|---:|---:|---:|---:|---|
| 0 | 0 | 0 | 0 | −1 | r |
| 1 | 0 | 1 | −1 | 0 | s′ |
| 2 | 0 | −1 | −1 | 0 | t |
| 3 | 1 | 0 | 0 | 1 | d |
| 4 | 1 | 0 | 0 | −1 | d |

The first three old points form a ternary line. Only $U_0=-w$ and
$V_0=w$ vary, so $r+s'+t=0$ for every affine reading, including its
constant term. The last two old points coincide. They arise from
distinct raw lifts over the same earlier label.

For an equation $F+aA+bB=0$ on the residual, with F old, the last
two points force $d+b=d-b=0$, hence $b=0$. The first three then
give $r=0$ and $s'=t=a$, forcing $a=0$. The theorem `detect` checks
these implications over `Fin 3`.

## The compatibility quotient

In namespace `WittCarryAtlas.RR25`, `Charts` assumes that old residual
equations are exactly the residual equations independent of the new
variables and that residual equations satisfy the five conditions above.
The grid hypothesis says its equations have an old grid equation as
old component and zero A coefficient, with B coefficient unrestricted.
This follows on the actual grid since A is free and B vanishes.

Write I and J for the old grid and residual equation spaces and G and
R for their extensions. The theorem `residual_eq` removes both new
coefficients from every residual equation. Then `membership` proves
$$
F+aA+bB\in G+R\quad\Longleftrightarrow\quad
F\in I+J\quad\text{and}\quad a=0.
$$
The map `splitQ` sends a class to its old class and its A coefficient.
The theorems `injective`, `surjective` and `preserves_sub` establish
an additive bijection with the old quotient times the ternary field.

For finite coefficient spaces the compatibility cost therefore
increases by one in degree one. The dimension interpretation and
verification of the chart hypotheses on the jets are external to Lean.
The proof makes no assertion about higher degrees or cut 54.

## Replay

Run from the repository root with the pinned toolchain.

```sh
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/WittCarryAtlas"
lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
LEAN_PATH="$tmp" lean -o "$tmp/WittCarryAtlas/RR22.olean" WittCarryAtlas/RR22.lean
LEAN_PATH="$tmp" lean WittCarryAtlas/RR25.lean
```
