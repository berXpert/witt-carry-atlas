# Cycle 46 forecast

Base f8682965edac8ab642cac62745936e7a855e812f.

Fix a baseline through m and extract common binary split degrees
on the projective prefix before deciding which pulse to insert.
I predict that one insertion followed by one shared high shift
and two degree-one brackets per family gives O(log m) families
in total, removing the aligned-window count. Reuse the smaller
projective coverage to create insertions by cubing. Expect full
cost O(m log m log log m (log log log m)²) or better.

Use all 16 products W of four degree-one positive H,K primitives,
a common baseline W^27 through 26, and insert H or K after W
at degrees 3, 6, 9 and 12. Predict projective separation by
degree 14 and exact first differences shifted by k for at least
one direction per pair. Check both directions including any
zero bracket. Also check all nonempty subsets of 1..10 on a
toy upper half through 120 with h=3. Each d should supply a
distinct pair (k,j) per upper target. Verify deterministic greedy
coverage and the averaging decrease.
