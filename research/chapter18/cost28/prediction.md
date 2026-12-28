# Fifteenth endpoint forecast

Base 86edb940fb5e74229dd3ed779cfa0a913e4c0494.
I expect 53980588138 to be sharp. I expect the plus
tests to need terms beyond the quadratic boundary,
and some of the previous minus paths to recur at depth two.

## Precision before census

Use row 15 at midpoint 2187. The linear map from baseline n
is valid through n/6−1 for the first array, n/2−1 for the
second. The first quadratic correction of the first array
entering row 17 is at 729. Once direct propagation is
killed at one of the pairs entering rows 19 through 27,
its influence first returns by cubing at 2187. At this
degree the second array entering row 17 needs its correction
at n/2 and the first entering row 19 its correction at n/6.
Later pairs have n/6 at least 6561. Thus the previous quadratic
algorithm is valid through 2187 inclusive provided the two
multipliers on unknown row-15 entries at 729 vanish.

For a longer test recompute the first two pairs by the full
windows through 3n−1 and 2n−1 respectively. Use the preceding
precision recurrence with exclusive input bounds s,t. The output
bounds are min(3s,n+t,n+s+e,3n) and min(3s,3t,2n+s,2n+t,3n),
where e=n/3 for a vanishing direct first multiplier and zero
otherwise. Cap both at 26244 after row 19. Use the linear
maps up to offset 6560 thereafter, retaining only results below
both propagated bounds. No extrapolation past this window.
