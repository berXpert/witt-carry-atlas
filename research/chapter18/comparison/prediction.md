# Prediction before rechecking the directed ties

Base `a875d05c47a8bc3bba4d6ae5f39afe0885dc42a8`. Use the same 298
representatives as [cycle three](../prefix/follow.txt). Orient the initial
tie so its trigger is positive, write its depth as k, and set
$E=B-A^2$, $g=A+B$. In the [family calculation](../collision/family.md)
replace the special discrepancy by E. The mixed term should contribute
$g^2E$ to the first unit and $-E/g$ to the second. I predict the
first surviving term of the comparison through $13k/3$ agrees with

$$
-g^4-(E/g)^3-g^2 E
$$

when E has order at least $7k/3$. In particular equality requires
order exactly $7k/3$ and leading coefficient opposite to that of g.
Test whether these two readings suffice on the sample. Keep failures
at earlier degrees and directly check both endings.

## Follow-up at vertex 397

After observing the first two outcomes and counting 22 shortest paths
of length seven, I expect no larger J than 240 among those 22 with
the same directed suffix. Test both signs on every path.
