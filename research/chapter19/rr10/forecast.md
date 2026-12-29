# RR10 forecast and budget

Base `bcc2a0f4511c98621c4102c06802307d76927ce8`. Before searching,
predict all ten local classes have representatives of support at
most 18. Expect 224 within-sector tests and 148 additional pooled
tests from tensor differences on the grid, each using at most
16 points. Predict the remaining 33 can be lifted from residual
tests with support at most 36. Seek two independent target pairings
of support at most 16. These are construction goals, not minimality
claims.

Use 157 cubic interpolation nodes per large block plus 132 residual
points. Budget 50 million entries per dense matrix, two million
candidate point pairs per search and 100,000 candidate tests per
family. Stream validation on the tracked RR8 image. Avoid listing
the billions of planes.
