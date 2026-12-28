# Y boundary forecast

Base `b07326cf07698c62ecdac07ba757fba690ab5d31`. Test all 640
paths, separating 512 recurring ones. Expect cancellation of the
unknown row-13 first coefficient at 1215, by the same multiplier
as at 1214. At twice K the two error entries for local digits
a,b and constant z should be
$$
 b(t_1 T+za u_1 U),\qquad a u_1 U+bz T
$$
where U,T are the exact midpoint readings of the first and
adjusted second arrays. Indeed the first positive sparse slot
plus the midpoint is the only new square term at $5n/6$ and
the shifted fourth power reaches the midpoint in its linear term.
Test for a nonzero total before seeking later hits. Compare with
the 403 complete starts and direct unprefixed ghosts.
