# Protecting cancellation at twelve ternary digits

See the [replay](../../../CHECKS.md#chapter-17). The two partitions share an arithmetic generator. The [ordinary baseline](../../chapter16/twelve/README.md) and [erasure convention](../../chapter16/guard/README.md) come from Chapter 16. This is a finite computation with a written optimality argument.

## Exact redundancy

Keep degrees 2 through 990 of one parent. Each loss deletes one known position anywhere. Both unequal signed orders and their absolute gap have the following minima.

|Losses|Extra linear checks over F3|Extra distinct raw degrees 991–1151|One optimal raw choice|Contiguous endpoint|
|---|---|---|---|---|
|1|1|2|992, 1004|1004|
|2|3|3|1007, 1008, 1013|1005|
|3|4|4|1013, 1016, 1023, 1033|1007|

For a nested raw schedule take any r+1 of the last row. For linear checks take the first 1, 3 or 4 rows below on columns 972, 984, 988, 990. Compute before loss.

    1 1 1 1
    0 1 0 1
    1 0 1 1
    1 1 1 0

Words 111101111212 and 111101121212 agree through 1004 and have orders (1458,1296). They remain indistinguishable under all linear schedules and the first raw example. Another pair 211112211221 and 211112212221 agrees through 1151 with orders (1458,1458).

## Proof and audit

Every pair with unequal labels must differ at more than r positions, exactly the condition for r known erasures. A pair differing at most three times agrees on one of four disjoint groups. Hash each group, then compare every candidate exactly and emit only for the first agreeing group. Hash collisions can only add comparisons. Both partitions produce the same 78 different-gap pairs, with 16, 21, 41 at distances 1, 2, 3. All straddle gaps 0 and 162. Thus for up to three losses every schedule on this base protects the flag iff it protects the gap. See witnesses.tsv for every short difference, oriented first minus second.

Every distance-one difference lies on one of four axes, so a sum of those coordinates covers them. A raw addition covers at most 15 of 16. With only r new degrees every degree would have to cover all 16. This excludes r or fewer within the tested pool. The file solution includes exhaustive counts for the minimum sizes.

For two linear checks each of the four axes must have a nonzero entry in both rows. Over F3 these columns occupy only two possible projective directions, represented by (1,1) and (1,2). Among 972,984,990 two columns must be proportional. Each pair of these axes has distance-two witnesses for both relative signs. One such difference is killed by both checks. Deleting those two original positions loses the target. Three checks for three losses would yield two checks for two losses by puncturing, equally impossible. Direct tests on all 78 differences certify the upper bounds.

## Geometry

Put the first six digits at one site, the remaining six and numeric outputs at another. A matrix with prefix rows and suffix-output columns has exact two-site wire dimension equal to its F3 rank. Degrees 983,984,985,987 separately attain 729. Any three deletions leave one intact. The scalar flag alone has rank 23. For the window including any repairs here the dimension stays exactly 729 even after three erasures. The linear checks are local combinations on the output side. The rank measurement is inspired by ATG. Optimality uses finite field geometry and distance, with no adelic inequality assumed. See the [four-input nonlinear repairs](../protection/README.md). Unrestricted raw degrees remain open.
