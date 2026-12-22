# D. Arithmetic on words and functions

[Roadmap](../ROADMAP.md) · [Word operations](../../ratios/rational/word-ops.md) · [Earlier limiting functions](../../ratios/common-series/arithmetic.md)

[Milestone 10.3](../../lean/WittCarryAtlas/Ratios/Realization.lean) realizes every rational ratio at least one. That existence theorem leaves a finer question. Which arithmetic operations can be performed by manipulating the input words while controlling the output scale?

The [new rescaled functions](../frobenius/profiles.md) give a second problem. For the limiting profiles, the first unequal ternary digit of two indices determines an exact separation degree. Test a digit recovery algorithm by comparing each candidate continuation against coefficients through that degree. Retain the strict cutoff in the comparison with finite words.

The [earlier 3-adic construction](../../ratios/common-series/adic.md) provides a comparison case. Its indices and normalization differ, so a correspondence between families needs an explicit map.

## Signed binomial cancellation

At a fixed slope, how many coefficients of two balanced powers can agree? The [proposed proof](astra/binomial/README.md) constructs arbitrarily large finite excess for either prescribed sign at every reduced slope at least one. The six-digit suffix preserves the slope while changing the scale. The [checks](astra/binomial/checks.txt) are finite. [Milestone 12](../../LEAN-PLAN.md#assignment-for-astra-lean) is planned. The attainable excesses at a fixed scale and bounds on normalized excess remain open.

## Two legal suffixes and a shared operator

The [operator study](operator-bridge.md) connects the silver transformation, rational block maps and the rescaled Frobenius action. The [projective argument](projective-blocks.md) proves on paper that two legal suffixes suffice to realize every invertible projective action at any fixed ternary precision. The proof of generation uses only the verified block formulas and elementary matrix arithmetic.

Use [the search tool](operator_bridge.py) from the repository root. For example, this produces a 233-digit suffix matching the silver action modulo nine on all admissible inputs after projective normalization.

~~~sh
python3 research/arithmetic/operator_bridge.py --matrix 2 1 1 0 --level 2
~~~

See [the computed examples](operator-results.txt) for the silver and addition-by-two matrices through modulus 2,187. Numerical order ratios over the reals and normalized projective residues carry different information.
