# Cycle 12 · Transport on truncated representatives

[Module](../../../lean/WittCarryAtlas/Binomial/Transport18.lean) · [Audit](Audit.lean) · [Pair derivation](../compose/README.md)

Base `8ae92ce7a663253a1773e3c2b5474eb3b5cee05e`. Work over
$\mathbf F_3[t]$. All endpoints are exclusive. Write $M=3m$ with
$m\ge1$. The relation `Rel p q N` means that $p-q$ agrees with a
cube below $N$. The theorem `Rel.read` gives equality of each
noncube coefficient below that endpoint.

## What descends

Write $T(x,j)=xt^{3j}$. Multiplying by $T(x,j)$ defines a map on
classes from precision $N$ to precision $N+3j$. The proof
`shift` transports both the cube witness and the truncation error.
The corresponding operation on cube roots multiplies by $xt^j$,
by `chain`. This includes zero multipliers.

Use $P=A^2$, $Y=B-aP$, $E=\beta B-P$, $z=\beta-a$, and output
responses $U,V$ with discrepancy $E'=zV-U^2$. The structure
`Windows` assumes the following statements on representatives.

| Input | Assumption |
|---|---|
| $P,B$ | Agree with cubes below $15m-1,17m-1$ respectively |
| $P,B$ | Agree with $t^{12m},\beta t^{12m}$ respectively below $14m$ |
| $U$ | Agrees with $xt^{18m}$ below $24m$ |
| $U$ | Agrees with $aP^2-bY^2$ modulo cubes below $33m-1$ |
| $V$ | Agrees with a cube below $51m-1$ |

The proof uses a square identity. If $p$ agrees with a cube $r^3$
below $n$ and with $T$ below $i\le n$, then
$p^2+Tp-(r^6+Tr^3)=(p-r^3)(p+r^3+T)$ vanishes below $n+i$.
The second factor vanishes below $i$ because the characteristic is
three. This gives both windows.

* **Wide** · $[E']_{17M-1}=[xt^{6M}(aP^2-bY^2)]_{17M-1}$.
* **Leading** · For $N\le17M/3-1$,
  $[E']_{N+10M}=ax(1+bz)t^{10M}[E]_N$.
* **Composition** · Assume a second window at scale $3M$ with
  inputs $U^2,V$, data $x,z$ and digits $c,d$. If $x\ne0$, the
  composite shifts by $40M$ with scalar $ac(1+bz)(1+d(z-c))$.

## What needs a lift

The theorem `obstruction` varies $B$ by $t^{3j}$. Every input
discrepancy class stays fixed. If $3\nmid i$, $Y_i\ne0$ and $x,b$
are nonzero, the wider outputs differ modulo cubes at degree
$i+3j+6M$. For example, take $M=9$, $a=b=x=\beta=1$,
$P=t^{36}+t^{44}$ and $B=t^{36}$. Changing $B$ by $t^{42}$
preserves its leading gap and changes the wider result at 140,
the first degree outside the leading guarantee. This is a formal
example on representatives. The [actual word example](../compose/README.md)
first differs at 142.

The proof takes the support and response hypotheses as inputs.
It does not verify them for words, characterize the smallest sufficient
supplement, or formalize parameter naturality or the census.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Transport18
lake env lean ../research/chapter18/formal12/Audit.lean
```

The targeted build passed. All 15 audited declarations reported
only `[propext, Classical.choice, Quot.sound]`.
