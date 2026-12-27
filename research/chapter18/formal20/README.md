# Cycle 20 · Synthetic Cohomology I in Lean

Base `c03f0a53a48cd9db9d742a0dd8f3ce05bebee562` on
`codex/lean-18-cohom20`. [Cohom20.lean](../../../lean/WittCarryAtlas/Binomial/Cohom20.lean)
formalizes the finite discrepancy space over F₃. All precisions are exclusive.

## Quotient and precision

For P = F₃[X], the space H(n) is the vector space quotient of P by
the sum of the image of cubing and XⁿP. The denominator is implemented
by vanishing at all degrees i below n with 3 ∤ i. Theorems
`mem_cubes` and `eq_iff` prove the cube description and identify equality
with the earlier [transport relation](../formal12/README.md).

The projections `cut` are surjective and compose. The kernel from n+1
to n consists precisely of the classes of aXⁿ. This class is zero iff
3 divides n or a = 0 (`cut_kernel`, `slot_zero`). Multiplication by a
fixed u respects equality of classes at n iff u itself has zero class
(`descends`). Necessity follows by comparing 1 with 0. So multiplying
arbitrary representatives does not give a product on H(n) for n ≥ 2.

## Maps and exactness

For x in F₃ and j ≥ 0 the linear map `move` sends [p] to [xX^(3j)p]
at any target precision ≤ n+3j. It has an identity law, composes by
multiplying scalars and adding shifts, and commutes with truncation
(`move_id`, `move_comp`, `natural`). At full precision and x ≠ 0
the following sequence is exact by `injective`, `exact_shift` and
`cut_onto`.

    0 → H(n) —move(x,j)→ H(n+3j) —cut→ H(3j) → 0

For the middle equality, subtract a cube agreeing below 3j, divide the
remainder by X^(3j), and multiply by x, whose square is 1. A zero
scalar kills the entire space. Injectivity need not persist after
discarding precision.

For lists of pairs, `path_comp` proves composition on **all classes**,
updating the trit and scale for the second list, even with intermediate
truncation if enough precision survives. For unit lists and nonzero x,
`path_kernel` says the full output vanishes exactly when the input
vanishes or the list has a Hit as defined in [List18](../formal15/README.md).
For actual words `realize` identifies the output with the class of
the new discrepancy under Start(w,m,x,β), unit pairs l and n ≤ 17m−1.
Here j = 5m(3^length(l)−1), and x in the displayed move is replaced by
the full signed product. This result concerns the leading window only.
It supplies no wider nonlinear response or claim of an arithmetic
cohomology theory for L-functions.

## Separate finite check of the cycle 19 boundary

[boundary.py](boundary.py) checks the two missing slots of each
[earlier jet](../formal19/README.md) for w = 211112122 and 0211112122.
Take p = A(w) below 488 and q = B(w) below 650. With y = q−p²,
compare A(w11) with p³+p⁴+p⁵−y² below 974 and B(w11) with y³+y⁴
below 1460. The uncorrected extension of the pair formula fails.
Both words give the same actual minus predicted corrections.

| Row | First extra degree | Correction there | Correction one degree later |
|---|---:|---:|---:|
| A | 972 | 0 | 0 |
| B | 1458 | +1 | 0 |

The script checks every earlier coefficient too. The correction X^1458
is a cube, invisible in H(1460). Its contribution under subsequent
nonlinear operations still requires attention. These are external
integer ghost checks for two words. A kernel proof of the four boundary
slots remains open.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Cohom20
lake env lean ../research/chapter18/formal20/Audit.lean
cd ..
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o lean/.lake/check20
python3 research/chapter18/formal20/boundary.py lean/.lake/check20
```

All 22 public theorems audited with only propext, Classical.choice
and Quot.sound or a subset. With dependencies built, local wall times
were 4.0 s for the targeted build and 2.7 s for the audit.
