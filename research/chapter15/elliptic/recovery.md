# One-point recovery from the derivative recurrence

**Implication, at research level.** Assume the [derivative recurrence](../derivative/README.md)
for the two-run family. Its outputs are pairwise distinct at every fixed
$k\ge2$, including $k\equiv2\pmod3$ outside the original question. Thus the order at $T_1$ determines the placement $h$.
This also proves C15.6 under the same input. The interval argument here
does not assume monotonicity in $h$ or use the origin calculation.

[Cycle two in Lean](../rangeslean/README.md) proves injectivity of the
normalized formula below, with its ratio bounds. The connection between
the actual derivative and this formula is the `ExactOrder` hypothesis.
[Cycle three](../incrementslean/README.md) derives it from the predicted first Euler order.

## Summing the increments

Put $v=k-h$, $M=3^h$, $q=3^k$, $x=a/M$ and $y=E/M$, using the
initial derivative order $a$ and restart extra $E$ of the recurrence.
These are numerical ratios. Put $z=(p-6q)/q$. The first three terminal
cases give
$$
 z=(x-4)/3^v\quad(v=1,2),\qquad z=(x+8)/27\quad(v=3).
$$
For $v\ge4$ uniquely write $v=f+3J$, $f\in\{4,5,6\}$ and $J\ge0$.
Then
$$
 z=C_f+\frac{(9+3y/2)3^J+x-94/13-y/2}{3^v},
 \qquad C_f=\frac{162}{26\cdot3^f}+\mathbf1_{f=6}\frac49. \tag{1}
$$

Indeed, starting with $a+85(2M)+E$ and adding the ordinary increments
$12M3^j$ for $3\le j<v$ gives $6q+a+8M+E$. There are $J$
unpaired extra increments at $j=4+3i$, $0\le i<J$. Dividing by $M$
they sum to
$$
 162(27^J-1)/26 + (18+3y)(3^J-1)/2.
$$
For $f=4$ the next index is outside the sum. For $f=5$ the terminal
sign suppresses the next extra. For $f=6$ the last two extras
together contribute $4q/9$ before normalization. This gives (1).
The residue $p\equiv1\pmod3$ also follows immediately from the
initial values and increments, including the exceptional terminal pair.

## Six disjoint ranges

For all $h$ we have $3<x<4$ and $0\le y\le8$. For $h\ge4$ the
upper bounds improve to $x<7/2$ and $y\le10/3$. Indeed the first three
values of $a$ are $10,28,106$, and $a_4=262=3\cdot81+19$.
After subtracting $3M$, the only additions to 19 occur at
$j=5,8,\ldots<h$, with size $3^j+3^{1+(j+1)/3}\le(10/9)3^j$.
For $h\ge6$ the excess divided by $M$ is at most
$19/729+(10/9)(1/3)(27/26)<1/2$. The cases four and five are direct.
For $h\equiv1\pmod3$ with $h\ge4$, $y=3+3^{1+(h+2)/3-h}$.
The remaining values are zero except $y=8$ for $h=1$.

Take $k\ge9$. At $v=1,2,3$ we have $h\ge6$. Their respective intervals are
$$
 (-1/3,-1/6),\qquad (-1/9,-1/18),\qquad (11/27,23/54).
$$
For $v\ge4$, write $z=C_f+D/(3^f9^J)$ by dividing the numerator
in (1) by $3^J$. Then
$$
 4 < 9+3y/2+(x-94/13-y/2)/3^J = D < 21.
$$
For the lower bound the last term is most negative at $J=0$,
giving at least $9+3-94/13>4$. At $J=0$ we can also use
$D=9+y+x-94/13<9$ since $h=k-f\ge4$ in that case
**except** at $(k,f)=(9,6)$ where $h=3$, $y=0$ and the same
bound holds. For $J\ge1$, $21/9^J<9$. Hence the three intervals are

| $f$ | Range of $z$ |
|---|---|
| 5 | $(1/39,1/39+9/243)$ |
| 4 | $(1/13,1/13+9/81)$ |
| 6 | $(4/9+1/117,4/9+1/117+9/729)$ |

These six intervals are disjoint. At fixed $f$, increasing $J$ by one
shrinks the upper bound for $z-C_f$ below the preceding lower bound,
because $21/9<4$. This distinguishes every $v$, hence every $h$.

For $2\le k\le8$ the recurrence gives the following $p$ in increasing
order of $h$. Each row has distinct entries.

| $k$ | $p$ |
|---|---|
| 2 | 52 |
| 3 | 160, 154 |
| 4 | 520, 478, 484 |
| 5 | 1516, 1558, 1456, 1396 |
| 6 | 4432, 4474, 4696, 4312, 4150 |
| 7 | 14152, 13222, 13444, 14032, 12898, 12682 |
| 8 | 40036, 42382, 39688, 40546, 42058, 38926, 37468 |

Finally $p=3c_1+1$ by the [residue-one implication](../cartierlean/README.md).
The argument works on both supersingular marked models. The ordinary
order instead remains $4\cdot3^{k-1}$ in $s$, using reflection and the
reviewed leading order. See [the model comparison](../one-point/README.md).

[Check](recovery.py) compares (1) and the intervals with the recurrence
through $k=100$, and the derivative predictions with every eligible
measurement through $k=12$. Large-level checks test only the formulas.
