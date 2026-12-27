# Which formal lifts come from words?

Vela · base `6263f188bccfc48646ea890db2fa3ec03599095c` ·
[Prediction](prediction.md) at `155acb2` · [Results](expected.txt)

At child orders $(486,972)$ **six of ten free trits are forced when
the incoming digit matches the trigger**. A second calculation,
starting at degree 164 after seven units, recovers the exact sets of
parent jets in all 6,374 raw fibers. Their largest cardinality is
eight. All eight fibers of that size span affine dimension four.
No nonsingleton fiber is affine.

The observation is the trigger s, g through 728 and E through 1244,
in the original word parameter. Here $g=s(X+W)$, $E=sW-X^2$ for
the child responses X,W. We seek the first parent response Y through
414. Y plays the role of A in the [lifting complex](../cohomology/README.md).
We use the [source classification](../source9/README.md) for coverage
by arbitrary initial zeros and eleven units, and the earlier digit
recovery. These are research arguments with finite checks outside Lean.

## Two unit steps

Take responses A,B after a zero run and $2j+1$ units, $m=3^j$,
$j\ge2$. Append units a and b, obtaining Y,Z then X,W.
By [sparse support](../support/README.md) the orders of A and B
are $2m$ and at least $4m$. The needed windows are
$$
 Y=B-aA^2,\qquad Z=A^3+aA^4+A^5+O(t^{12m}),
 \qquad X=Z-bY^2,\qquad W=Y^3+bY^4+O(t^{18m}).
$$

For Z use the [auxiliary row comparison](../differential10/README.md#extra-precision-for-z)
at its full bound. In the last $2j$ unit positions, counted backwards
from zero, positions $2r,2r+1$ have preceding order at least
$4m/3^{r+1},2m/3^{r+1}$, respectively. The multipliers
$T_0,T_1,T_2=9,21,27$, $T_{l+3}=9T_l$, give products at
least $12m,14m$ by $T_{l+2}\ge3T_l$. The seed unit at $2j$
has preceding depth one and $T_{2j}\ge21m$ from $j=2$ onward.
Earlier zeros have cost $3^{l+1}$ times depth one. At the initial
row use the smaller of $T_l$ and $3^{l+1}$ at the word length,
still at least $12m$. These comparisons include zero runs of any
length. In the [auxiliary ghost reduction](../../../lean/WittCarryAtlas/Ternary/GapCoefficients.lean),
$9\operatorname{ord}A,3\operatorname{ord}B\ge12m$. Hence the
auxiliary response agrees with $A^3$ below $12m$.
In the [unit update](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
keep the fifth power too. Every other omitted term starts at or
above $12m$. At Y,Z the orders are at least $4m$ and exactly $6m$,
so the scale P is $12m$ and [aux_window](../../../lean/WittCarryAtlas/Ternary/CrossingWindow.lean)
gives the W estimate. The fifth power there starts no earlier than
$20m$.

## An obstruction invisible to the child equation

At $m=81$ put $x=A_{162}=X_{486}$, $s=Y_{324}=W_{972}$.
For $i=1,2,4,5,7,8$,
$$
 \boxed{E_{1215+i}=x(1+bs)Y_{405+i}.}
$$
Indeed the preceding W estimate at $m=27$ makes B a cube below 432.
Thus $Y_{405+i}=axA_{243+i}$. The square of A uses just the cross
term with its leading monomial, since the second possible exponent
is 216. At $729+i$ the cube in Z vanishes, the fourth power contributes
$axA_{243+i}$, and the square of Y in X contributes $bsY_{405+i}$.
Here the second possible Y exponent is 378. Finally W is a cube
in the required window and only the cross term of X with its
leading monomial survives in the square. These identities use
$2=-1$ in the field.

If $b=s$, at most $3^4=81$ of the $3^{10}$ formal pairs remain.
If $b=-s$ the six equations test consistency instead. The
[checker](predict.py) verifies them for every generated extension.

For example `11111111112` has $s=b=x=2$ and $E_{1216}=Y_{406}=0$.
Change the true lift to $Y+t^{406},g+t^{732}$. This still solves
$E+g^2=sY^3$ through 1244: both sides change by $2t^{1218}$
since $g_{486}=1$ and its next possible term is at 648.
But the boxed equation would require $E_{1216}=1$. The modified
pair cannot arise from a word with these observations.

## What linear elimination alone misses

[check.py](check.py) relaxes the first pair of input series by
retaining the proved sparse lists and freeing their coefficients
starting at $3m,5m$. Apply the windows above from a chosen starting
level through 81. At each step keep the next $n=\min(m,30)$ terms
of Y from $5m$ and of X from $9m$. Products of two unknown tails
start beyond these intervals. The fourth power of A here uses
only the leading term of its cube. For W keep $\min(3m,30)$
terms from $15m$, using $Y^3$ and the leading term of $Y^3$
times Y for the fourth power. Other needed X coefficients are
free at the next step. All these operations are affine.

At 81 the output equations compare the 30 E slots starting at
1215 and the ten parent slots starting at 405. Eliminate all
internal variables and take the rank on the parent columns with
E fixed. At starting level 9, [the dimensions](ranks.txt) are
one through four on 1,168 of 1,344 unit suffixes. On 160 suffixes
the dimension is nine and on 16 it is ten. My five-trit prediction
fails for this relaxation. The suffix determines the early lists,
and each suffix occurs, so the computed dimensions refer to
consistent affine systems. They are upper bounds on word freedom.

## Exact prediction from smaller prefix jets

[predict.py](predict.py) removes the relaxation using the
[finite rows](../../../exploration/finite-coverage.md#exact-finite-rows)
through 164. The initial zero chain has 78 distinct complete states
and is stationary at 77. From each, visit every seven-unit suffix.
At $m=27$ this gives 1,360 distinct pairs of retained blocks.
In the following table all endpoints are inclusive, and entries
refer to the unshifted degrees.

| m | Input A | Input B | Y | X | W |
|---|---|---|---|---|---|
| 27 | 54–110 | 108–164 | 108–164 | 162–272 | 324–434 |
| 81 | 162–272 | 324–434 | 324–434 | 486–758 | 972–1244 |

For each row, remove $t^{2m},t^{4m}$ from A,B and likewise
$t^{4m},t^{6m},t^{12m}$ from Y,X,W. Work with $m+30$ input terms
and $3m+30$ output terms. The cube expands precision, the two
terms of X in $A^4,Y^2$ are shifted by $2m$, and the terms in
$A^5$ and $Y^4$ in X and W respectively are shifted by $4m$.
Only at 27 are the latter two needed, each for three coefficients.
Thus every choice of the next four units has determinate output
from the retained blocks. At the final step retain just $Y_{324}\ne0$.
Since W starts at 972, g through 728 comes from X alone. Its square
in the discrepancy needs X through 758 because X starts at 486.

Grouping by the resulting child observation gives a necessary and
sufficient table for Y through 414 in this parameter. The prediction
does not consume the old observations. The optional comparison checks
**set equality at every key** against all 178,752 rows of the earlier
[degree-758 calculation](../lift10/README.md). For each set the
checker subtracts one member and row-reduces the differences over
the ternary field. Even the six three-element fibers have dimension
two. The [forecast](prediction.md) of a two-direction span for an
eight-element fiber also fails: each spans 81 points. Only eight
of those points actually occur in that fiber.

## Replay

From this directory with Python 3.9+, C++17 and assertions enabled,
run the new predictions independently.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u ranks.txt -
python3 -B predict.py | diff -u <(sed '$d' expected.txt) -
~~~

To include the comparison, use the existing parent export or
regenerate it with the following commands.

~~~sh
rows=$(mktemp)
python3 -B ../orbits/zeros.py --parent > "$rows"
python3 -B predict.py "$rows" | diff -u expected.txt -
~~~
