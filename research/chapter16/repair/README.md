# A three-moment test for the second reading

Base `b4f6cbac177023c5954cd40e5bbdce5dbcb5ed7b`. Written proof with
a [finite replay](check.py). At length seven the correction by $f_2$
works entirely through the square of the first digit. In particular
the alternate scalar
$$
f_n+\mathbf1_{X_1=0}
$$
also attains **all 44** internal scalar rank ceilings through the
tested lengths three to ten. It leaves every value on words beginning
with 1 or 2 unchanged, including the four [broken mirrors](../link/README.md).
This is a different output function. The indicator is nonlinear in
the input digit, while adding $f_2$ is linear in the readings.

## Closed form at every length

For ternary length $n\ge2$, modulo its constant value on the zero word,
the second Chapter 15 reading is
$$
 f_2-f_2(0)=(-1)^n\left[
 \left(\binom n4-n+1\right)X_1+n^2 X_1^2-X_2\right].
$$
The coefficient triple after removing the sign has exact period nine.

| n modulo 9 | first digit | first digit squared | second digit |
|---|---:|---:|---:|
| 0, 3, 6 | 1 | 0 | −1 |
| 1, 8 | 0 | 1 | −1 |
| 2, 7 | −1 | 1 | −1 |
| 4, 5 | 1 | 1 | −1 |

### Five reverse coefficients suffice

Use the [reverse coordinate recurrence](../structure/README.md) with
variable z and only the first two digits x,y allowed to be nonzero.
By triangularity this suffices. Write $R_m$ for the reversed coordinate
including its digit, $Q_m$ for the all-zero specialization, and
$D_m=(R_m-Q_m)/z^{2m+1}$. The numerator starts at least there over the
integers by the order argument in that recurrence. The reading at
$n=m-1$ minus its constant is $[z^4]D_m$.

All subsequent series equalities are modulo three and $z^5$ unless
specified otherwise. For $m\ge2$,
$$
 Q_m/z=V=-1-z-z^3-z^4.
$$
Indeed this holds at m=2,3 by integer expansion. Through degree five
only lag one contributes to Q. The explicit term at degree j is
$(-1)^j\prod_{i=1}^{j-1}(1-3^m/i)/j$. For $m\ge3$, changing m to
$m+1$ changes it by a multiple of three in the 3-local rationals,
since each i and j costs at most one factor of three in its denominator.
A congruence in Q gains a factor of three on cubing, so division by
three preserves the comparison. This proves stability.

For $m\ge4$ only two linear terms contribute to $D_m$.
After normalization a lag k starts at $3^k-1-2k$, already 20 at
k=3. A second copy of the digit difference costs another $2(m-k)$,
putting it beyond degree four for k=1,2. This exclusion by degree is
made over the rationals before reduction. In the linear terms the
power cancels its divisor. The recurrence becomes
$$
 D_m=-V^2D_{m-1}-z^4 D_{m-2}.
$$
For the lag-two term only the constant of $V^8$ matters. In the
reverse recurrence each removed pure digit power starts at $3^m$,
above the degrees in use. Direct integer expansion gives
$$
 [z^0]D_2=-x,\quad
 D_3=x(1+z-z^4)+x^2(-z^2+z^4)-yz^4.
$$
Thus the constant of D alternates, and
$D_m=-(V^2-z^4)D_{m-1}$ with $V^2-z^4=(1-z^4)/(1+z)$.
Raising this ratio to $k=n-2$ gives
$(1-kz^4)(1+z)^{-k}$. In its product with $D_3$, the coefficients
of x and its square at degree four are respectively
$\binom{k+2}4-k-1$ and $1-\binom{k+1}2=n^2$ in the field.
This proves the formula. The ninth power of the ratio equals one
through degree four by Frobenius, and the table rules out period three.

## Rank consequences and limitations

Use the [central spaces](../defect/README.md) $W_j$, for
$j=\lfloor(n-1)/2\rfloor,\lceil(n-1)/2\rceil$. For a vector u
annihilating $W_j$, take moments against $X_1,X_1^2,X_2$ on the prefix,
setting missing digits to zero. Denote them by $M_1,M_{11},M_2$.
The pairing of u with the baseline of $f_n+f_2$ equals its pairing
with the old baseline plus
$$
 (-1)^n\left[(\binom n4-n+1)M_1+n^2M_{11}-M_2\right].
$$
Constants disappear since $W_j$ contains the constant column.
When $\dim W_j$ is one short of the ceiling, reaching that ceiling
is equivalent to **some** annihilator having nonzero updated pairing.
When the original baseline lies in $W_j$, the displayed correction
alone decides. If all three moments vanish on the annihilator space
then the second reading cannot change the rank. When three divides n,
the second reading cannot detect a purely quadratic missing direction.
There is no all-length conclusion that these obstructions are absent.

At seven the single left relation of the [last reading](../late/README.md)
has total weights $(2,2,2)$ over the three first-digit fibers. Its
moments are $(0,1,0)$. So every affine change in the first two digits
misses it, and the indicator of any one first-digit value detects it.
For all the measured lengths the exact test for
$f_n+A X_1+B X_1^2+C X_2$ is as follows.

| Length | Necessary and sufficient for every scalar cut ceiling |
|---|---|
| 3 | $A+B\ne1$ |
| 7 | $B\ne0$ |
| 4, 5, 6, 8, 9, 10 | All 27 choices |

The indicator of zero equals $1-X_1^2$, so its parameters are
$(0,-1,0)$ up to a constant. A constant shift does not affect these
internal ranks since the final digit already supplies the constant.

Run `python3 research/chapter16/repair/check.py /tmp/table14-` with
the [central tables](../central/README.md). The replay checks the two
initial expansions, recurrence coefficients, every observed $f_2$,
all 27 choices at both central cuts and all internal cuts for the two
selected corrections. The [output](results.txt) gives n, cut,
dimension of W and number of bad choices.
