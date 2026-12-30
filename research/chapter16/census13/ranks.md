# Why normalization can increase the cost

**On descendants of the length-twelve ties the raw gap flag costs
7 at every positive block count $k$. The normalized gap flag costs
$4k+3$.** The second support is smaller. It selects just sixteen
negated pairs, while the first selects $12\cdot 2^k$ pairs.

This is a research argument under the [depth law](../balance/proof.md)
with [finite input checks](results.txt). The scalar flag marks both
orientations of a pair. It is zero on words outside the specified
descendants, including any ties born later. Costs use the [exact line
model](../cost/README.md#why-the-cost-on-a-line-is-exact) over the
ternary field, with the digits at $1,\ldots,n+2k$ and a single scalar
output one unit beyond them. The output cut has rank one. A one-hot
encoding of the two answers defines a different tensor.

## How a gap travels

Start with any fixed length $n$ and a set of ties closed under
digitwise negation. For one pair write the depths as $m,M$ and the
two orders on each side as $(f,g),(F,G)$. Assume opposite delayed
signs, the transfer windows and the strict bounds between six and
eight times depth. The new depth is twice the old one. A block
consists of zero then a unit. With the fast unit on each side,
the two orders on the first side become $(8m+f,14m)$. With the delayed
unit they become $(14m,8m+g)$. The other side follows the same rule
with capitals. The delayed sign at each new stem is the appended unit.

Let $H$ denote the larger order at the new stem. We compare $H$
to its counterpart either directly or after dividing each by the
corresponding **new** depth.

* For the normalized comparison a fast step transforms the two
  normalized orders $(x,y)$ into $(4+x/2,7)$, a delayed step into
  $(7,4+y/2)$. On switching branch the difference disappears.
  An initial difference in $f/m$ survives exactly on constantly
  fast steps, one in $g/m$ on constantly delayed steps. The first
  choice gives alternating units. The second gives a constant unit.
  Together there are four possible suffixes, indexed by branch and
  first unit. The two branches can both qualify at a parent.
* With equal depths the raw comparison is identical. At unequal
  depths a switch makes the normalized orders agree, which forces
  **different** raw orders. On a constant branch the raw difference
  after $k$ steps is
  $$
     8(2^k-1)(m-M)+z-Z,
  $$
  where $(z,Z)=(f,F)$ or $(g,G)$. We check at each unequal pair
  that the value at $k=1$ has the strict sign of $m-M$ for both
  choices. It keeps that sign thereafter. Consequently every
  suffix of $k$ blocks qualifies for each unequal pair.

These computations only require the transfer rule on this tree.
They do not assume that every high stem in the atlas is generated.

## Suffix ranks

The indicator of a single allowed suffix is a product of digit
indicators. So is the indicator of all block suffixes, by requiring
zero and a unit in alternation. Write the tensor as a sum of at most
four terms, each a parent indicator times one of the four specific
suffix indicators above. For the raw flag use only matched-depth
parents in these four terms and add the unequal-depth indicator
times the indicator of all block suffixes. These supports are
disjoint on the full words. Each term contributes at most one
dimension at any cut at or after the original $n$ digits.

Suppose all four specific terms occur. Write $d=4$ when these are
the only terms, $d=5$ when the unequal-depth term also occurs. At
a cut after $q$ complete blocks, or after their following zero,
write $h=k-q$ for the number of unit positions still to come.

1. The four remaining suffixes are distinct as soon as $h\ge2$.
   Two successive units distinguish the constant and alternating
   cases, and their signs distinguish the two orientations. When
   $h\ge3$ the all-block indicator is independent of these four,
   since there are more than four choices of the remaining units.
   Hence for $h\ge d-2$ the right factors are independent.
2. For $q\ge2$ the left factors for the four specific terms have
   disjoint nonempty support. The additional left factor, when
   present, uses disjoint parent rows. Thus in this range the
   cut rank is exactly the rank of the remaining right factors.
   This is $d$ for $h\ge d-2$, four for $h=2$ and two for $h=1$.
3. For $q=0,1$ and $h\ge d-2$, independence on the right leaves
   just the rank of the fixed left factors. At a cut inside the
   parent, $k\ge d-2$ likewise means adjoining the suffixes preserves
   the rank of the horizontal concatenation of the parent matrices.
   This follows by applying a dual basis to recover each parent
   matrix separately.

Going from $k$ to $k+1$ for $k\ge d-1$, the preceding description
keeps the initial ranks and the final short suffix ranks fixed. It
inserts exactly two ranks $d$ in between. The cost increases by
$2\log_2 d$ per block. In particular the raw and normalized
increments from length eleven are $2\log_2 5$ and $4$, respectively,
once $k\ge4$. The finite check expands both transfer branches through
five blocks and compares the supports with the product description.

## The even control

At length twelve the raw flag has **only** the all-block term.
The twelve unequal pairs are exactly the twelve parent pairs in
the [forecast](forecast.md). Write their representatives as
`1222a1120c0b`, with $a,b$ units and $c$ arbitrary. Include their
digitwise negatives. This support has rank two after each of the
first seven digits. Indeed the initial digit selects the orientation,
and the eighth digit still distinguishes the two orientations.
The free unit at position five is independent. After digit eight,
every remaining choice is independent, giving rank one throughout
the suffix. Multiplication by the all-block indicator preserves
these ranks. Hence the cost stays seven.

[Finite inputs](check.py) give the delayed sign $b$ and $f=g$
for every parent here. At $c=0$ the depths are 282 and 290 with
$f=13m/2$ on either side. At nonzero $c$ the depths are 564 and
580 with $f=4m+1458$ on either side. Thus both normalized
coordinates differ exactly when $c$ is a unit. This restriction
preserves the first eleven ranks.

In the normalized comparison the sequence consisting of $b$
followed by the $k$ new units must be **constant or alternating**.
For $k=1$ every pair of units works, giving cost seven again.
For $k\ge2$ split these $k+1$ units after any nonempty proper prefix.
When one side has just one unit, the two units index independent
rows or columns, since the other side fixes the pattern and phase.
Otherwise both sides distinguish all four possibilities, giving
rank four. Each such split occurs twice, before and after an
intervening zero. There are two end splits and $k-2$ interior
ones. The cost is therefore $7+4+4(k-2)=4k+3$.

A count of positive words alone would miss the cost of specifying
which sequence of signs to retain.
