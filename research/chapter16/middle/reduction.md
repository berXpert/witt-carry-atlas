# Two adjacent cuts suffice at each length

Research proof for [C16.47](../cost/README.md). Fix a ternary length
$n\ge3$ and write $a=\lfloor(n-1)/2\rfloor$. It suffices to prove

$$
r_a=3^a,\qquad
r_{a+1}=a+2+(3^{n-a-1}-1)/2.
$$

This is a reduction, with both central equalities still required.
For example at ten digits the targets are 81 and 127 at cuts 4 and 5.
At two digits the single internal cut is [known](../structure/README.md).

## The change of regime

Write $B_j=j+1+(3^{n-j}-1)/2$. The ambient dimension increases
strictly and $B_j$ decreases through the internal cuts. Since
$n-a\ge a+1$, $B_a\ge3^a$. Put $b=a+1\ge2$.
Then $n-b\le b$ and $2b+1<3^b$, giving $B_b<3^b$.

## Propagation to the left

A dependence of the prefix rows at j gives one at j+1 by appending
the same fixed digit to every row in the relation. The new relation
is the old one restricted to suffixes starting with this digit, with
the same nonzero coefficients. Thus full row rank at a implies full
row rank at every earlier cut.

## Propagation to the right

Use the [Chapter 15](../../chapter15/README.md) decomposition
$f_i=c_i X_i+g_i(X_1,\ldots,X_{i-1})$ with $c_i\ne0$.
At an internal cut j the following indexed family spans the columns.

- The constant and $f_1,\ldots,f_j$.
- For each $i>j$, all $g_i(X_1,\ldots,X_j,u)$ as u ranges over
  the $3^{i-j-1}$ intervening strings.

Indeed the constant comes from varying digit j+1, and setting digit i
to zero exhibits each listed restriction. Family size is $B_j$.
Its independence is equivalent to attaining that bound.

Suppose the family is independent at j, and j+1 is internal.
In a putative relation at j+1 fix digit j+1 to zero. The reading
$f_{j+1}$ becomes the listed $g_{j+1}$, and each later restriction
indexed by u becomes the restriction indexed by 0u. The constant
and earlier readings are unchanged. These are distinct **indices**
in the family at j. Their independence forces every coefficient
to vanish. This proves propagation to the right.

## A concrete target for a proof

At each central cut index the prefix functions by their reduced
monomials. Remove the constant and the j linear monomial rows by
eliminating the first j readings and the constant. The pivot block
is triangular with nonzero diagonal by the decomposition above.
The remaining matrix has $3^j-j-1$ rows and $(3^{n-j}-1)/2$ columns.
The two required statements are full row rank at a and full column
rank at a+1. At ten digits these matrices have shapes 76 by 364 and
237 by 121. The [nonlinear coefficient](README.md) supplies at least
one nonzero entry after elimination, but one entry alone does not
establish either central rank.

## Consequence for geometric cost

Keep the [unit-spaced line](../cost/README.md) and all ternary words.
With $C_n$ the cost of the numeric probes, the proved bounds give

$$
\log_2(n(n+1)!/2)\le C_n\le
\lfloor n^2/4\rfloor\log_2 3-\lfloor n/2\rfloor+O((\log n)^2).
$$

The left side uses $r_j\ge j+2$ inside and $r_n=n$. To see the
upper estimate, sum the logs of the triangular bounds. For the
first a cuts use $j\log_2 3$. For the remaining internal cuts put
$k=n-j$ and use
$k\log_2 3-1+\log_2(1+(2j+1)/3^k)$.
There are $\lfloor n/2\rfloor$ such cuts. The last logarithms
contribute $O((\log n)^2)$ for $k\le\lceil\log_3 n\rceil$ and a
bounded geometric tail thereafter. The output adds $\log_2 n$.
The sum of $\min(j,n-j)$ is $\lfloor n^2/4\rfloor$.

**Conditional prediction.** If C16.47 holds, the upper estimate
becomes an asymptotic equality with the same error. Relative to
the full response cost $n(n+1)\log_2(3)/2$ from the independence
argument, the ratio would converge to one half. This limit is open.
The comparison concerns numeric entries and exact linear maps.
