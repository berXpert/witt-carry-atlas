# The binary staircase lower bound in Lean

Base `3a31126d21fdeacbf748de06c4143bae92f3d7bc`. This formalizes the
lower bound in the [distance frontier](../distance/frontier.md).
Fix a site after $s$ input bits and write the remaining suffix as
$(v,b)$ with $t$ bits in $v$ and one final bit $b$. Let $S$ be the
span of suffix rows there. Assume $S$ contains every function of
$v$ alone. In Lean this is `Base S`.

[Rank.lean](../../../lean/WittCarryAtlas/Stairs16/Rank.lean) takes
the derivative $f(v,1)+f(v,0)$. Its kernel inside $S$ is exactly the
functions independent of $b$. Thus the rank is $2^t+h$, where $h$
is the dimension of the derivative image.

[Restrict.lean](../../../lean/WittCarryAtlas/Stairs16/Restrict.lean)
spans the restrictions of all rows to all possible values of the first
$i$ bits of $v$. The base assumption passes to this new row space.
A derivative is determined by its $2^i$ restrictions, each in the
new derivative image. Therefore $h\le 2^i h_i$, where $h_i$ is
the dimension after restriction. This inequality holds even without
the base assumption.

[Product.lean](../../../lean/WittCarryAtlas/Stairs16/Product.lean)
combines these facts. Assuming also full prefix ranks $2^j$ for $j<s$,
the product of ranks at the fixed site satisfies

$$
P\ge 2^{s(s-1)/2}\prod_{i=0}^{t}
\left(2^{t-i}+\left\lceil h/2^i\right\rceil\right).
$$

[Witt.lean](../../../lean/WittCarryAtlas/Stairs16/Witt.lean) instantiates
this result with the constant and any set of genuine binary coefficient
degrees. By [the flip identity](../bit/README.md), the derivative image
equals the span of the same degrees at the preceding level, over every
fixed prefix. The constant coordinate contributes zero to that image.

The lower bound assumes no scheduled minor theorem. Verifying the two
rank hypotheses for specific readings, proving attainment, and optimizing
over sites are separate questions.
