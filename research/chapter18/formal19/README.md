# Cycle 19 · shorter inputs for the two controls

Base `18cd603a6fc6574e07a67ec3fd57740aa375ed82` on
`codex/lean-18-delay19`. [Delay19.lean](../../../lean/WittCarryAtlas/Binomial/Delay19.lean)
reduces the remaining [cycle 18](../formal18/README.md) tests on 14 units
to a polynomial in two jets on **11 units**. All precisions below are
exclusive unless labelled otherwise.

## Kernel-checked reduction

For any leading zero count z take w = 0^z 21111212211.
Let p agree with A(w) below 974 and q with B(w) below 1460. Then
`reconstruct` proves A(w212) agrees below 3890 with

    y = q + p²
    x = p³ − p⁴ + p⁵ − y²
    predict = y³ + y⁴ + x².

Here all operations are over F₃. The theorem allows arbitrary higher
coefficients in p and q. Its proof applies the general `pair` theorem
at m = 81, k = 2432, t = 3890. For a Start state at m and signs a,b,
`pair` gives A and B after appending ab below k and t from inputs below
k−18m and k−12m, provided 27m ≤ k ≤ 36m and
t ≤ min(54m, 3(k−12m)). The cube of a difference triples precision.
The fourth power of A gains at least 18m. The first square gains 6m,
and the second gains 12m. The final square after the pair gains another
1458, since the new A has order at least 1458. This explains why k
must reach 2432 for this argument. Iterating the same pair theorem one
step earlier at m = 27 delivers at most 972 and 1458, two coefficients
short in each jet.

## Finite evidence and assumptions

[check.py](check.py) requests A and B from the integer ghost driver through
1459 inclusive, discards A above 973 and evaluates the displayed polynomial
by direct convolution. It checks the first term and first noncube term.
The complete nonzero degrees through 3889 were as follows, all with
coefficient 2 = −1.

| z | predicted support | inner degree (+1) | terminal degree (−1) |
|---|---|---:|---:|
| 0 | 3889 | 22846 | 101578 |
| 1 | 3807, 3885, 3888, 3889 | 22600 | 101332 |

The last two columns follow in Lean via `noPrefix` and `withPrefix`,
conditional on jet agreement and the finite first-term tests on
`predict`. The script supplies external evidence for those premises.
Neither the ghost driver nor its polynomial evaluation is verified by
the kernel. No assumption on the 14-unit response or on auxiliary
coefficients remains in these two theorem statements.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Delay19
time lake env lean WittCarryAtlas/Binomial/Delay19.lean
time lake env lean ../research/chapter18/formal19/Audit.lean
cd ..
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o lean/.lake/delay19check
time python3 research/chapter18/formal19/check.py lean/.lake/delay19check
```

Local wall times with dependencies built were 3.54 s for Lean source
verification, 2.61 s for the audit and 0.13 s for both finite checks
excluding driver compilation. Lake reported 2.9 s for the new module.
All four public theorems use only propext, Classical.choice and Quot.sound.
