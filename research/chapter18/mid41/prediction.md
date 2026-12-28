# Projection after a high relative lift

Base b3fe23e78c8f54234afe098c09cd9bc56cbff045.

I predict that one rotated family with at least 3^(2w)
parameter settings admits a sparse prefix with more than
half of all w-slot readings in a later adjacent interval.
A random low prefix should give collision probability
3^(-2w) because the leading matrix of each parameter
difference is invertible. Two equal families should cover
the whole interval by addition. I expect w of order log m
in O(m) pairs while retaining both midpoint trits and
both zero-prefix readings. No requirement is imposed on
the gaps outside the interval.

Freeze the relative high-weight controls k=(3^(r+1)−1)/2,
d=(3^b+1)/4, (r,b,w)=(3,3,1),(5,5,2). Use the
cycle 40 positive H pulse assembled from two certified
nilpotent powers and a cycle 39 direct S pulse at d.
Compare U W and W U at k+d. Project at offsets
3^(2w−1)+1 through 3^(2w−1)+w after k+d.
Test both signs, midpoint (1,0) and (0,0) on the
central fiber, offset pair (1,2) or (2,0), and both
unprefixed and prefixed words by the inherited recurrence.
Use the cycle 36 prefix table and try up to 32 sequences
of six H,K,S loops from seed 4100+ℓ. Require exact
coverage of all 9 or 81 interval targets. Compare variant
counts and costs to single-slot controls at the same
positions. If needed show a new forecast before expanding.
