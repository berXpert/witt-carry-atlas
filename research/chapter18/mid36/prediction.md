# Frozen joint-offset test

Base b14612eed364c772da6818fade787834ab8d18c2.

For M=3^n at n pairs, fix both leading signs as in mid35
(the second constant can vanish), sparse slots 1 through m
and both exact midpoints. Test the next positive offsets
α=A[3M+1], β=B[5M+1]. I predict β is identically zero
from five units on and α can vary even at fixed exact length.
At five units and later the pair p,q sends β to zero and
α to pℓ(1+qz)α + qzβ with z the new second constant.
Any nonzero survivor with z nonzero forces q=z.
I predict simultaneous prescription at sufficiently large
length but expect a possible obstruction at nonzero midpoint
or fixed zero prefix. Test both signs and all zero prefixes
by complete ghost states through 46, then widths 0 to 3 by
recurrence before lifting. Check every α trit and both midpoint
trits including zero and preserve failed cases.
