# Counting insertion positions

Base 0367447fe00c8e105fc1801ef653cbce8228963c.

Predict an O(m log² m (log log m)³) full bound. Replace metric
growth by fixing a common product of many short blocks and inserting
an H or K pulse at a single cut. Together the cut readings recover
every block projectively. Use aligned windows and factor the final
shift into decreasing place values to bound its direct cost.

Test the twelve-block binary H,K inputs, one degree-one primitive
per block. Use degree-three H,K insertions through degree four,
where the first jet already identifies the block. Expect all 4096
products to be identified jointly by baseline and cut readings.
Within the largest common baseline fiber expect at least one cut
to distinguish more than one jet, with agreement through degree
two. Freeze the tie rule as lexicographically least baseline.
Verify twice-shifted bracket span on all nonzero traceless
directions and two actual signed alternatives at degrees eight
and eleven using shifts three then two followed by two degree-one
brackets, through degree eighteen.
