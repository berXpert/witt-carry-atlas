# Where agreeing differences come from

Base `8c392b1bffd18d3e6e27932eeeead99c994b7263` · [Forecast](prediction.md) `e3f0e7b` · [Ghost check](check.py) · [Output](expected.txt)

The [classification](../lifts24/README.md) counts observation classes.
These two examples show how an agreeing pair arises. Both use
$s=u=1$, $r=0$ and append `22`. At width w observe g through 728
and E through $1214+w$, then target g through 2186 and target E
through $3644+w$. Compare parents through $404+q$ and $1214+q$
respectively, $q=\\lceil w/3\\rceil$. The early parents agree.

## Two different words at width 27

Subtract `21111212111` from `21111112122` in word coordinates.
The source parent difference is $2t^{405}$ through 413 and the
appended difference is $t^{1215}$ through 1223, exactly the
[formal shift](../formal24/README.md). The next width reveals
a nonzero difference in E at 1242 and target E at 3672.
The parent also differs at 414. At width 27, observing just
one further g coefficient already separates the words at 729.

## One word in three parameters at width 81

Take `21222112211` unchanged and compare it with itself under
each of two substitutions tangent to the identity. Each acts
jointly on the word and its extension. The source and target
E jets are fixed through 1295 and 3725. The g jets are fixed
through 728 and 2186. Yet for each nonzero trit c one obtains
the exact differences
$$
 Y(f)-Y=c t^{405}\\pmod {t^{432}},\\qquad
 P(f)-P=-c t^{1215}\\pmod {t^{1242}} .
$$
The g differences at 729 and 2187 are nonzero. The agreement
is lost at the first refinement.

To reproduce f, read its line labelled `composition` left to
right. At position h starting with 1, substitute
$t+c_h t^{h+1}$ for t in the current series. The checker tries
all three trits, requiring the original E coefficient at $1214+h$
and the desired Y coefficient at $404+h$ for $h\\le27$. Here
each step has a unique choice. The final comparison checks
all retained coefficients, including the target measurements.
The substitutions witness existence. No uniqueness among all
formal parameters is claimed.

The words were located with the [short windows](../lifts23/data.py).
Run `python3 -B check.py "$scratch/ghost" | diff -u expected.txt -`
here with the integer driver in [the cycle checks](../../../CHECKS.md#cycle-24).
