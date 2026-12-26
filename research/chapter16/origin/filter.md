# A stronger test for three final units

Use the R case of the [backward reduction](../converse/README.md).
At z assume $d=x$, $e\\ge2x$, and the [unit-pair windows](../unitstates/README.md)
$W_0\\ge6x,W_1\\ge9x,W_2\\ge18x$. Write A and B for the responses at z.
Take a,b units, $X=B-aA^2$ of order $2x$, and c its leading
coefficient. Put $J=X-cA^2$ and $r=o(J)>2x$. At a tie $c=a$
and J is the delayed child. Above a tie $c=-a$ and J is B.

Set $L=(a-b)A^4+A^5+bcA^2J-bJ^2$. The unit-pair formulas give
$A(zab)=A^3+L+O(6x)$ and $B(zab)=X^3+bX^4+O(9x)$.
Since $X^4=A^8+O(6x+r)$, the correction to $bA^8$ can start
before $9x$ when $r<3x$. Keep it in the following comparison:
$$
A(zabc)=J^3+cA^3L-cL^2+bX^4+O(9x).
$$
Here $O(k)$ means order at least k. The second order is $9x$.
A term below that rules out descent.

* For $b=-a$ the degree is $\\min(3r,7x)$ unless $3r=7x$.
* For $b=a$ the competing lowest terms are $J^3$, $bA^5J$
  and $(b+c)A^8$. Indeed the remaining terms start no earlier
  than $\\min(3x+2r,6x+r,9x)$, above the minimum when it is
  below $9x$. At a tie the exact degree is $\\min(3r,5x+r,8x)$
  except when $2r=5x$ or $r=3x$. In the latter case cancellation
  requires the leading coefficient of J to equal that of A.
  Above a tie the degree is $\\min(3r,5x+r)$ if $r<4x$
  and $2r\\ne5x$. At $r\\ge4x$ this expansion alone gives a
  lower bound of $9x$.

[Replay](filter.py) checks stems through nine digits and both sign
choices against the order tables. The window recurrence has
$W_2\\ge3W_0$. Of 6,624 tests, 4,124 have a unique lowest term.
The [log](filter.txt) records boundaries separately and counts rises
at 14 and 15 half-units. These observations overlap the broader
filters and must not be added to their counts.
