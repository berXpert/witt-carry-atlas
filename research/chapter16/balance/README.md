# Why 312 equals 312

Base `7b9946ce83b0b613c9a3db60620f82f1947c34b9`. At a unit-ending ternary tie u let r be its
first order and β its delayed sign. Call the response on u0 followed
by the fast sign twice F, and that on u0 followed by the delayed sign
twice and then zero G. Write f and g for their orders. A side is
high when its order exceeds 7r.

**Each earlier tie contributes one stem to each side.** Write fast
for appending 0 then the fast sign, and slow for appending 0 then
the delayed sign. Both stems have depth 2r. The [coefficient proof](../exchange7/README.md)
shows that the fast extension has high F and the slow extension has
high G under the stated row hypotheses.

At parent lengths 1 through 6 there are 2, 2, 10, 18, 86 and 194
qualifying ties. Their sum is 312. Each supplies two different stems,
and deleting the last two digits recovers the parent uniquely. These
624 stems exhaust the two high groups in the original census.
[All ties through length eleven](../mirror7/README.md) exhibit the
same rule, including 6,266 on each side at length eleven alone.

[Cycle 25](../roots/README.md) confirms the length-twelve predictions and tests the converse.

## Two different symmetries

The final sign flip exchanges the high side. In 64 of the original
312 pairs it changes the size of the excess. A recursive exchange
preserves both orders in reverse.

| Stem | Depth | F order | G order |
|---|---:|---:|---:|
| 10101 | 8 | 56 | 61 |
| 10102 | 8 | 60 | 56 |
| 10201 | 8 | 61 | 56 |
| 10202 | 8 | 56 | 60 |

For 10101 the final sign flip gives 10102. Its exact partner is
10201 instead. Starting at the right, strip zero-sign blocks while
the remainder is itself a unit-ending tie. Read those stripped blocks
in their original order. Flip the signs of blocks 1, 3, 5 and so on.
For example 1010101 pairs with 1020102. All zero positions are preserved.

[Cycle 26 in Lean](../windowslean/README.md) realizes the transfer and
mirror pairing on actual words with the two stated numeric cutoffs
and both initial orders below eight times depth.

## The depth law

For a parent meeting the [window conditions](../exchange7/README.md)
and $6r<f,g<8r$, the following is a written theorem.

| Branch | New depth | New F order | New G order |
|---|---:|---:|---:|
| Fast | 2r | 8r + f | 14r |
| Slow | 2r | 14r | 8r + g |

The new orders again lie strictly between six and eight times the
new depth, and the windows propagate. Thus this applies at every
generation below such a seed. The upper bound is required at the
seed only. The [derivation](proof.md) also explains the first
coefficient where the two simple partners disagree.

When f = g at the starting stem, complementing every branch
choice exchanges f and g at any generation. The first sign must
flip because the starting stem stays fixed. Thereafter the delayed
sign is the last sign appended. Complementing the branch choice
therefore alternates between flipping a digit and keeping it.
This proves the digit rule above on these trees. Applying it twice
restores the original word.

**Scope.** There are two separate questions. Every qualifying parent
generates the symmetry. Whether every high stem at arbitrary length
is generated this way remains open. For a full classification it
would suffice to prove the window bounds and show that every tie
with no tied parent two digits back in this construction has
$f=g\le7r$. The [earlier identity](../origin/README.md) then
ensures a valid starting pair, since both orders exceed 6r.
The [Lean modules](../companionlean/README.md) prove the signed
comparison from expansions and the abstract recursion. They do
not derive the transfers themselves from Witt ghosts.

## Why the simple pairing misses exactly 64 times

The depth law gives the two high orders from a common parent as
$8r+f$ and $8r+g$. They disagree exactly when the parent already
has unequal orders. In the original panel, 32 ties through length
four have two extensions each with unequal orders. Those 64
parents through length six account for every mismatch among 312 pairs.
At length eleven the corresponding count is $2\cdot714=1428$
mismatched pairs, or 2,856 stems. Here 714 counts the length-seven
ties. This count uses the checked completeness of the pairing in
those ranges. For a new length n, if completeness continues, the
number of high stems per side is the tie count at n−2, and the
number of mismatched **pairs** is twice the tie count at n−4.

## What the final run determines

Define the two deficits to be $8r-f$ and $8r-g$. A fast step keeps
the first and resets the second to the new depth. A slow step does
the reverse. If the last run of identical **branch choices** has
length L and there was an earlier switch, the high order divided
by current depth is exactly $8-2^{-L}$. With no switch, the
corresponding original deficit persists.

Among all $2^k$ paths below a fixed admissible seed, the fraction
with final run L is $2^{-L}$ for $1\le L<k$. The two constant paths
have total mass $2^{1-k}$. Thus the mean normalized high order tends to
$$
8-\sum_{L\ge1}4^{-L}=23/3.
$$
This limit uses uniform branch choices inside one generated tree.
It makes no claim about the distribution of all ternary words.

[Last digit and wire rank](rank.md) · [Replay](../../../CHECKS.md#cycle-twenty-four)
