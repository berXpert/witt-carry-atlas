# A single possible long match in a whole tree of unit pairs

Cycle 28 · Vela · Base `a1c86cb4ac6fd8a155f387da746fe0c1adb42bba`.
[Short-window application](short.md) · [Entry checks](check.py) · [Results](results.txt)

**Written result.** Start at any unit-ending word before a first
[exceptional zero](../../../exploration/growth.md) with the orders
$(d k,e k)$ in either row. Append any number of unit pairs, allowing
all four choices at every step. Update $k$ at the new word.
Write $A,B$ for its first two responses, $o$ for order at zero
and $b$ for the leading coefficient of $B$. Define $j=o(D)-de k$.
At most **one word in the entire tree**, including the starting word,
has $j\ge\lambda k$.

| $d$ | $e$ | $D$ | $\lambda$ | $g$ | $\mu$ | Maximum number of pairs to check |
|---:|---:|---|---:|---:|---:|---:|
| 3 | 5 | $A^5+B^3$ | 1 | 1 | 2 | $3v_3(k_0)$ |
| 9 | 14 | $A^{14}-bB^9$ | $5/2$ | 4 | $13/2$ | $8v_3(k_0)$ |

Here $k_0$ is the starting value. The bound concerns the length of
a single possible path. Every other path fails the test permanently
at its first deviation. Thus each starting word has a finite
decision procedure, even though new starting words need not have
bounded length. If a long match occurs, a wider comparison may still
be needed at that one word.

The [earlier series argument](../../../exploration/stem-rays.md)
uses two lists of rational powers at $5/3$. The proof below instead
keeps ordinary integer exponents of both polynomials. It adapts
the [noncube idea at 17/9](../../../exploration/ratio-seventeen.md#proof-that-a-model-term-survives).
It requires no test that a fractional expansion terminates.

## The two strict windows

Give an exponent $n$ weight $n/k$. Keep $A$ strictly below $d+\lambda$
and $B$ strictly below $e+\mu$. For signs $i,c$ put $M=B-iA^2$.
In old weights, the update at the pair $ic$ is
$$
 A'=A^3-cM^2+O(3(d+\lambda)),\qquad
 B'=M^3+cM^4+O(3(e+\mu)).
$$
Here $O(r)$ means weight at least $r$. Indeed the [growth
transitions](../../../exploration/growth.md#simultaneous-induction)
give orders $(e,3d)$ at the intermediate word and $(3d,3e)$
after the pair. The new scale is $3k$. In the
[unit identity](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
the first omitted terms in $B(vi)$ have weights at least
$\min(9d/2,4d)$, and in $B(vic)$ at least $\min(9e/2,5e)$.
Both bounds suffice, including the strict endpoint $4d$ when $d=3$.

The constants satisfy
$$
 2e-3d=1,\quad 2d-e=g,\quad 2\lambda=1+g,\quad
 \mu=\lambda+g,\quad e=3g+2.
$$
Thus the square in $M$ is known up to the required $B$ cutoff.
In $A'$ the square of $M$ has an error of weight at least
$2e+\mu=3(d+\lambda)$. In $B'$ the corresponding bounds are
$3(e+\mu)$ and $4e+\mu\ge3(e+\mu)$. So the windows propagate
even if every displayed error bound is attained.

## A permanent obstruction

Call a term off the grid if its exponent is not divisible by three
in the current variable. Use relative weight, subtracting the weight
of the leading term. Record the first off-grid relative weight as
$+\infty$ if none occurs in the retained window. In $A^2$ the first
such term is at exactly the same relative weight as in $A$. The
two leading cross terms add with coefficient two when the first
off-grid term is later than the leading term. When it leads, its
square is off the grid already.

An off-grid term of $A$ in its window forces $j<\lambda k$.
Indeed $A^e$ retains the first such term since $3\nmid e$, while
$B^d$ is a cube. The leading exponent of $A$ is divisible by three.

Suppose $M$ has an off-grid term at relative weight $w<\mu$.
Then $A'$ has its first one at
$$
 v'=(1+w)/3<\lambda.
$$
The cube cannot interfere. In $B'$ the first off-grid term can
occur no earlier than $(e+w)/3=v'+g+1/3$ from the fourth power.
For either next sign this puts the first off-grid term of the new
$M$ at $g+v'<\mu$ from the square alone. This argument iterates.
**Both choices of $c$ and every subsequent tail are excluded.**

## Following the only remaining path

At a node where both windows consist of cubes, divide all exponents
and $k$ by three, repeating as necessary. This is possible because
$3\nmid e$ and the leading exponent of $B$ is $ek$. It preserves
the weight tests and all the recurrences on the retained windows.
Call the resulting scale $K$.

If $A$ has no off-grid term now, $B$ has one and both signs give
the permanent obstruction for the next step. Only this node can
pass. Otherwise let $v<\lambda$ be the first off-grid weight of
$A$. This node fails. There is at most one sign $i$ for which $M$
has no off-grid term, since the two possibilities differ by a
signed square of $A$. For that sign $3\mid K$ and $M=L^3$ on
the retained window. Undo the cube in the next pair by dividing
all output exponents by three. The new scale is again $K$, with
$$
 A_c=A-cL^2,\qquad B_c=L^3+cL^4 .
$$
Let $l$ be the first off-grid relative weight of $L$, of weight
$e/3$ at its leading term. The two corrections first have possible
off-grid contributions at relative weights
$$
 u=1/3+l,\qquad e/3+l=u+g+1/3.
$$
These are exact inside the strict windows by the square argument
and $L^4=L^3 L$. Knowing $L$ to relative weight $\mu/3$ suffices,
since $1/3+\mu/3=\lambda$.

Unless $u=v$ and the first off-grid terms cancel in $A_c$, the new
first weight is $\min(u,v)$ in $A_c$. The term in $B_c$ is strictly
later than that weight plus $g$. Thus this child fails and the
permanent obstruction applies to all its children. **At most one
choice of $c$ remains** since the two signs give opposite coefficients.
This also covers $u=+\infty$.

After a cancellation, either the next normalization reduces $K$,
or the process ends, or another pair can escape the permanent
obstruction. In the last case $B_c$ must have its first off-grid
term at the same relative weight as $A_c^2$ measured from $B_c$.
The display forces the new weight in $A_c$ to be $v+1/3$.
Hence at fixed $K$ there are at most $\lceil3\lambda\rceil$ steps
on the remaining path, counting the final step that stops or reduces
$K$. Only scales divisible by three can take such a step. There
are at most $v_3(k_0)$ such scales. This proves both assertions.

## Why the choice can matter

Formal input windows need not come from words. For either row,
take $k=3$, $A=t^{3d}(1+t)$, $B=\sigma t^{3e}+A^2$, with
$\sigma=-1$ for $e=5$ and $+1$ for $e=14$. The starting comparison
fails the long test. The only possible first sign is $i=1$.
After dividing exponents by three the choice $c=1$ gives
$A_c=t^{3d}$ and $B_c=\sigma t^{3e}+t^{4e}$. This passes the long
test. Thus one cannot discard a possible path solely because the
starting comparison is short. The [replay](check.py) includes both
formal inputs. Neither is claimed to be a reachable counterexample.
