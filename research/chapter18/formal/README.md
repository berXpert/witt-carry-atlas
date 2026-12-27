# 18.3 · What changing the parameter preserves

[Cycle 1](../assignments.md) · [Lean source](../../../lean/WittCarryAtlas/Binomial/Arc18.lean)

Base `d57976e7d6c43fd19a648956a825760d91228f8c`. Lean 4.30.0,
with the project's pinned mathlib. The module imports
`WittCarryAtlas.Binomial.Seed`, which brings in the signed residual,
its normalization and the seed computation.

## Statement

Over $\mathbb F_3[t]$ write $P_k(f)=f(t^k)$ with $k>0$. If the
first term of $A$ is $\alpha t^d$, the first term of $P_k(A)$ is
$\alpha t^{kd}$. The same holds for $B$ and for their signed residual
$R=B^b-\lambda A^a$, since $P_k(R)=P_k(B)^b-\lambda P_k(A)^a$.
Thus for finite order $I=ad+J$ and $d>0$,

$$
I'=a(kd)+kJ,\qquad d'=kd>0,\qquad (kJ)d=Jd'.
$$

The zero residual stays zero in both directions of the equivalence.
No ratio is assigned in that case. The proof uses
[First.subst17](../../../lean/WittCarryAtlas/Ternary/Parameter17.lean)
with a monomial of coefficient one. It requires no separability, so
$k=3$ is included. Allowing $k=0$ would fail already for $t-1$,
whose substitution is identically zero.

## Formal scope

All names below are in `WittCarryAtlas.Binomial.Arc18`.

| Theorem | What it proves |
|---|---|
| `first_subst` | The first coefficient is unchanged and its index scales by $k$. |
| `residual_subst` | The signed residual commutes with composition, even at $k=0$. |
| `zero_iff` | For positive $k$, the substituted residual vanishes exactly for identities. |
| `contact` | For two first terms, positive depth and a given finite residual order $ad+J$, both first terms, the scaled contact and the unchanged ratio follow. |
| `word_contact` | On a genuine word, the tied orders, matching sign and finite normalized unit excess imply the same conclusions. |
| `seed_contact` | For 10220011 and $\lambda=-1$, the substituted depths are $63k,72k$, both signs are $-1$ and contact is $8(63k)+k$. |

In particular $k=3$ gives depths $189,216$ and residual order $1515$.
This is a calculation on the substituted seed polynomials. Equal
depths and excess alone do not establish equality with the polynomials
of any other word. The argument assumes no safety condition, uses no
finite truncation and gives no uniform bound across different words.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Arc18
lake env lean ../research/chapter18/formal/Audit.lean
```

The build passed. Each of the six declarations above reported exactly
`[propext, Classical.choice, Quot.sound]` under `#print axioms`.
