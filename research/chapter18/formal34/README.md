# Cycle 34 · sparse shears and signed words

Base `10d3a1ec2ba208e1b738b36e845e1be25e8efe46` on
`codex/lean-18-shear34`. [Shear34.lean](../../../lean/WittCarryAtlas/Binomial/Shear34.lean)
verifies the pair action and the zero-fiber calculation in the
[finite sparse realization proof](../cost33/realization.md).

## Truncated action

The ring is F₃[x]/(x^(m+1)), keeping slot indices 0 through m.
The variable x records sparse indices. A state is a pair (X,Y)
in this ring. The constant map `ct` descends evaluation at zero.
Both P and Q are permutations, with explicit inverses. The factor
1+pℓx is a unit because x is nilpotent.

For a pair p,q first apply P, then Q using the new second constant z.

    P(X,Y) = ((1+pℓx)X, Y+pℓX+p)
    Q(X,Y) = (X+qzx(Y+z), Y)

Theorem `constants` proves that if X(0)=ℓ is nonzero then the
new constants are ℓ and Y(0)−p. The ring formulas define the action.
Their identification with the arithmetic sparse arrays is external.

## Zero fiber

Take Y(0)=0 and write yₚ = Y+pℓX. For either nonzero p the loop
Lₚ applies Pₚ, then Q₁, then the inverse of Pₚ. Theorems `shear`
and `zero_fiber` prove preservation of both constants and

    yₚ ↦ yₚ
    y₋ₚ ↦ y₋ₚ − ℓx(1+pℓx)⁻¹ yₚ.

`doubleP` proves P₋₁ P₁ sends (X,Y) to ((1−x²)X,Y−xX).
Two additional identities in this ring use only positive pairs.

* `two_pair` applies (p,p) then (−p,1), giving
  ((1−pℓx)(X−xY),(1+pℓx)Y).
* `opposite` applies (1,−1) then (−1,1), giving
  ((1−ℓx)((1+ℓx)X+x(Y+ℓX)),(1−ℓx)Y+xX).

## Length accounting

`Word.seq` uses chronological order. `Word.run` evaluates each
signed expression as a permutation. Theorems `run_qStep`,
`run_pStep` and `run_loop` identify the respective actions.
Theorem `accounting` checks that all digits used are nonzero and
gives the following numbers, counting a pair as one letter.

| Expression | Letters | Signed exponent |
|---|---:|---:|
| Q₁ | 2 | 0 |
| Pₚ | 3 | 1 |
| Lₚ | 8 | 0 |
| P₋₁ P₁ L₋₁⁻¹ L₁ | 22 | 2 |

`Word.expansion` proves exact positive lengths a+(M−1)b for a
positive and b negative occurrences when each inverse is available
in M−1 pairs. `Word.period_length` derives such a realization for
Lₚ and its inverse, both of length 4M, **assuming** M > 1 and
T^M = identity for every legal pair on the full state ring.

## Remaining proof boundary

The common period, leading matrix brackets, induction producing
all higher orders, control of the final second constant and padding
to arbitrary large lengths remain research arguments. The positive
two-pair identities alone give no coverage or optimal-length claim.
The development also leaves the gate application to genuine words
outside Lean.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Shear34
lake env lean ../research/chapter18/formal34/Audit.lean
```

The targeted build passed. The 40 audited declarations used at
most propext, Classical.choice and Quot.sound.
