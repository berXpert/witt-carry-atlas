# Amplification by replacing the last digit

Base `fd070d9cba0c95cb8950c2cf7cf15c49816150ad`. Finite experiments,
including four successive replacements. No extrapolation is certified.

For a word ending in a nonzero digit c, replace c by (−c), c, (−c).
Thus a final 1 becomes 212 and a final 2 becomes 121. This operation
commutes with digitwise negation. It changes the final digit of the
previous word, so these are not descendant paths in the prefix tree.

Write m for the larger signed child order and Δ = m(−w) − m(w).
The two seed pairs below are ties throughout the checked range, with
common depth d = 162 times 3 to the power k and smaller signed order 2d.

| k | Length | d | 122111111 family · m, m on negative | Δ | 122211212 family · m, m on negative | Δ |
|---|---|---|---|---|---|---|
|0|9|162|426, 411|−15|423, 433|10|
|1|11|486|1278, 1233|−45|1269, 1297|28|
|2|13|1458|3834, 3699|−135|3807, 3889|82|
|3|15|4374|11502, 11097|−405|11421, 11665|244|
|4|17|13122|34506, 33291|−1215|34263, 34993|730|

The first family fits $\Delta_k=-15\cdot 3^k$, hence constant
$\Delta_k/d_k=-5/54$. The second fits $\Delta_k=9\cdot3^k+1$,
or $\Delta_{k+1}=3\Delta_k-2$. The extra unit comes from the negative
word's order $432\cdot3^k+1$. If this persists, its normalized gap
tends to 1/18. A general amplification claim fails. For example, applying
the same replacement to `122211111` produces `12221111212`, off the
tie boundary at (486,1134).

## Scope of the search

At length eleven, among all 1,024 pairs with no zero, 672 pairs tie
and 27 fail reversal. The observed absolute gaps are 3, 4, 9, 10, 12,
15, 28 and 45. Separately, take the nine length-nine positive-side
[representatives](../families/README.md) and insert two arbitrary ternary
digits after the first position, requiring a zero somewhere in the
result. Deduplication gives 1,177 pairs, 519 tied pairs and 13 failures.
Two exhibit a gap of 20 with unequal depths, including `12221112001`
whose edge is (705,564) versus (580,725). All failures in these two
surveys begin with 122 on the selected side. Neither survey establishes
a universal prefix restriction.

## Replay

From the repository root with Python 3.10+, C++17, GMP and assertions on

```sh
D=research/chapter16/origins
T=$(mktemp -d)
c++ -O3 -std=c++17 "$D/samples.cpp" -lgmp -o "$T/samples"
python3 "$D/verify.py" "$T/samples" --survey
```

Omit `--survey` for just the two families. The sampler uses the
[ancestry scanner](../ancestry/scan.cpp) for packed polynomial powers
and orders. It visits only requested prefixes. Precision is $500\cdot3^k$
for the families and 1500 for both surveys. Missing orders abort the
check. At depth 17 the largest initial modulus is $3^{20}$, fitting
32 unsigned bits. Later residual steps use at most $3^{19}$ with
sums below $2\cdot3^{19}$. A cube needs fewer than 128 bits per slot
since $65536^2(3^{20})^3<2^{128}$.
