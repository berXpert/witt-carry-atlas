# The boundary m = 3d

Base 3a31126d21fdeacbf748de06c4143bae92f3d7bc. Conditional research
proof extending [the strict cases](../multipliers/README.md). We use
the same notation, with fast sign a and delayed sign b at a tie w of
depth d, and assume the same basic windows. Take $m=3d$.

At wb write $E=A(wb)$ and $J=B(wb)$. Both have order $3d$.
Define

$$h=\operatorname{ord}(E+J),\qquad k=\operatorname{ord}(E-J).$$

Exactly one order exceeds $3d$ because the two leading coefficients
are equal or opposite over $\mathbb F_3$. Assume $\max(h,k)<4d$.
For arbitrary signs r and s the signed predictions are

| Suffix | Sorted orders | Delayed sign |
|---|---|---|
| b00s | $4h,\ 2h+9d$ | s |
| b0rs | $18d,\ 9d+3k$ | −r if $k>3d$, otherwise equal |
| 0a0b | $8d,\ 15d$ | b |

The last row additionally assumes $C(w)-A(w)^3+A(w)^5=O(6d)$.
It follows from [transfer](../transfer/README.md) twice since the
first step needs precision strictly beyond $5d$.

## Why the two cancellations separate

At $S=wb0$ write $X=E+J$, $Y=B(S)$ and $C_S=C(S)$.
The [window argument](../multipliers/README.md) before the strict
comparison of E and J still gives

$$Y=O(9d),\quad C_S=J^3+O(12d),\quad W_1(S)\ge27d.$$

Indeed $B(wb)$ starts with $A(w)^3$, $C(wb)=O(9d)$ and
$Y=C(wb)-EJX$. The reduction cutoff for $C_S$ is at least $27d$.
Shifting once more by zero or a unit gives $W_0\ge27d$ for a unit,
and for a zero the comparison with $\phi G_1(S)$ gives
$C(S0)=O(27d)$ since the shift costs at least $9h$ and
$\operatorname{ord}Y\ge9d$.

At S0 put $H=X+Y$, $I=C_S-XYH$. Then H has order h and
$I-H^3=-E^3+O(12d)$. The repeated-sign identity gives

$$A(S0ss)=-H^2(I-H^3)+O(18d).$$

Its order is $2h+9d<18d$. Switching the final sign changes the
response by a nonzero multiple of $A(S0s)^2$, of order $4h<2h+9d$.

At Sr put $P=Y-rX^2$, $Q=B(Sr)$ and $Z=A(Srs)=Q-sP^2$.
Here P has order $2h$, and $Q=J^3+O(12d)$ by the unit formula.
Thus $Z=J^3+O(12d)$, and $C(Sr)=P^3+O(27d)$ by the window above
and reduction cutoff $\min(18h,27d)$. The next unit formula gives

$$B(Srs)=P^3+O(24d)=-rX^6+O(24d).$$

For the child of sign −r this yields

$$A(Srs(-r))=r(Z-X^3)(Z+X^3)+O(24d).$$

The two factors equal $-E^3$ and $(E-J)^3$ modulo $O(12d)$.
This proves the second row since $9d+3k<21d$. For $k>3d$ the other
child has order $18d$ by subtraction. For $k=3d$ we have $h>3d$,
so $B(Srs)$ has order above $18d$ and both children have order $18d$.

## Replay

Run `python3 research/chapter16/equality/check.py /tmp` with atlas1 through atlas13 in /tmp,
Python 3.10+, g++ and GMP. [The check](check.py) uses a temporary copy
of [the adaptive scan](../ancestry/scan.cpp) with A replacing its square
in the final comparison to compute k and h independently of descendant
readings. It verifies the windows and the ancestor certificate from
[the strict cases](../multipliers/README.md) for every equality tie of
lengths 1–9 in both orientations. All ordered pairs matched.

| Cancellation | Roots | 0a0b | b00s | b0rs |
|---|---:|---:|---:|---:|
| Sum | 1,026 | 1,026 | 2,052 | 4,104 |
| Difference | 496 | 496 | 992 | 1,984 |

The 2,052 sum cases for b00s and 1,984 difference cases for b0rs
account for all 4,036 misses of the previous extrapolation. The
upper bound on h and k holds throughout this finite panel. Its
persistence at greater lengths remains open.
