# High-degree numeric probes from residual ghosts

Base `c5ba70c949d64b9b77615aaee9f0797552495f88`. A finite test of the
[interior rank conjecture](../cost/README.md) on all ternary inputs.
The last rank in each row is the output rank, excluded from the count
of interior cuts.

All 36 interior cuts through nine digits attain the conjectured upper
bound. This extends the earlier 15 checks by 21. The nine-digit case
fills all 81 prefix rows at the fourth cut, then drops to 46 dimensions
at the fifth cut. These finite checks leave the all-length claim open.

| Digits | Distinct vectors | Ranks | Cost |
|---:|---:|---|---:|
| 7 | 2187 | 3, 9, 27, 18, 10, 8, 7 | 22.808983 |
| 8 | 6561 | 3, 9, 27, 45, 19, 11, 9, 8 | 28.878912 |
| 9 | 19683 | 3, 9, 27, 81, 46, 20, 12, 10, 9 | 35.771931 |

## Computation

The [extractor](high.cpp) uses the GMP power routine from the
[residual scanner](../ancestry/scan.cpp). It retains all degrees below
$3^i$ at coordinate i. The initial row i for $1\le i\le n+1$ is

$$
(1+t^{3^i}-(1+t)^{3^i})/3 \pmod{3^i}.
$$

After k digits, let $R_0,R_1,\ldots$ be the remaining rows.
Row j at coordinate $k+j+1$ is known modulo $3^{j+1}$. For a digit c
the new row $j-1$, $j\ge1$, on nonconstant coefficients is

$$
(R_j-(R_0+c)^{3^j})/3 \pmod{3^j}.
$$

This removes the next known term of the Witt ghost equation. Constant
coefficients are reset to zero. Each successive cube gains a power of
three of precision by binomial expansion, so any lift of the first row
suffices. Each division is checked for exactness. A cube of length L
and maximum entry M has coefficients bounded by $L^2M^3$.
The packed slots exceed this bound. The bound itself fits the
scanner's 128-bit accumulator even using $L=3^{11}+1,M=3^{12}$.

Only the final digit admits a shortcut in this replay. Write
$D=3^n-1$. The preceding row has degree D with nonzero top coefficient,
checked at every prefix. Relative to last digit zero, the new row
changes by $-c R_0^2-c^2 R_0$ on nonconstant coefficients.
The last probe has degree $2D$ and therefore changes by $-c$.
All earlier probes have higher degree. Thus one final cube supplies
the three rows at a common prefix. The seven- and eight-digit ranks
were also checked by running the residual update on every last digit.

The [driver](check.py) checks bijectivity and each triangular digit
difference on the whole table, then computes ranks with independent
row elimination. Each suffix and probe pair gets a separate column.
Packing a coefficient into one byte allows a row addition with
multiplier one or two before reducing modulo three, since each byte
is at most six. This computes exact ranks over the ternary field.
Costs are sums of base-two logarithms, rounded to six decimal places.

## Replay

Run from the repository root with Python 3, g++ and GMP. The final
integer limits the number of digits. The driver uses up to nine
parallel prefix jobs. [Recorded output](results.txt)

```sh
g++ -std=c++17 -O3 research/chapter16/high/high.cpp -lgmp -o /tmp/high
python3 research/chapter16/high/check.py /tmp/high 9
```
