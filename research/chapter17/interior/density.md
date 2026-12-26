# Why the zero test becomes common

Consider the [eleven coefficients](README.md) at offsets 1 through
16 prime to three. Among words whose vector is **nonzero**, let Z
count those with zero residue and T count those with nonzero residue.
The length-ten seed data give $(Z,T)=(96,136)$.

A zero vector stays zero. From a nonzero vector, the next vector is
nonzero exactly when $1+q\gamma$ is nonzero. If the old residue is
zero, either choice of p gives nonzero $\gamma$, with just one
surviving q. If the old residue is nonzero, choosing p equal to it
permits both q and gives zero residue. The opposite p permits just
one q with nonzero residue. Therefore

$$
Z'=2T,\qquad T'=2Z+T.
$$

Each generation multiplies the nonzero count by at most three and
the population by four. The proportion passing the zero-vector test
thus tends to one. Even if all vulnerable words eventually pass, the
fraction of the population excluded by this filter tends to zero.

| Length | Nonzero vector and zero residue | Nonzero vector and nonzero residue | Zero vector |
|---|---:|---:|---:|
| 10 | 96 | 136 | 24 |
| 12 | 272 | 328 | 424 |
| 14 | 656 | 872 | 2,568 |
| 16 | 1,744 | 2,184 | 12,456 |
| 18 | 4,368 | 5,672 | 55,496 |
| 20 | 11,344 | 14,408 | 236,392 |

[Replay](density.py) from the Cycle 2 scratch directory with Python 3.
The rows after length ten are predictions of this recurrence.
