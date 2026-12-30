# A second test with the absolute order removed

**Exploratory prediction from levels through twelve.** This is separate
from the frozen derivative forecasts at `c13d2bcb`. The level thirteen
ghost computations have started. No level thirteen quotient comparison
was used in choosing the rule.

In the common coordinate $s=x-1$ put
$L=\sum u_{3j-1}s^j$, $R=\sum u_{3j+1}s^j$, and $H=L/R$.
By the [two-model inversion](../cartierlean/README.md), $H$ is accessible
from the two supersingular readings even after multiplication by a
common power of $s$ and a common unit. Both series are odd. Measure
orders in $z=s^2$ after taking the ratio.

Write $H_h$ for this series at fixed $k$. For $k=13$ I predict the
following first differences for $H_h-H_{h+1}$, using trits $1,2$.

| $h$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Order | 2 | 1 | 1 | 29 | 38 | 74 | 656 | 1046 | 2126 | 17558 | 28370 |
| Trit | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 |

The first ten columns were observed at twelve. The last is a new
extrapolation. With $M=3^h$ and $a=a_h$ from the [prefix recurrence](../derivative/README.md),
the candidate order $c$ for $h\ge5$ satisfies
$$
6c-2=\begin{cases}
a-4M/3 & h\equiv1\pmod3,\\
4M-a+2 & h\equiv0,2\pmod3.
\end{cases}
$$
The sign for $h\ge4$ is predicted to be $(-1)^h$.
At $h=4$ the first line would give $c=26$, already contradicted by 29.
This is a fitted rule to test, with no claim of proof.
