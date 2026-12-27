# The third scale breaks both compressed lookups

Base `ef17ce16c0a21933c879eefc7cd8bb10ed989f3f` · [Prediction](prediction.md) `c2a6b18` · [Replay](expected.txt)

Both predicted failures occur. Among all 2,048 words in $\{1,2\}^{11}$,
1,344 have orders $(486,972)$. These give counterexamples to extending
the [two-scale rules](../scaling/README.md) with the same readings.
The census, optimal costs and raw cutoff here cover only these ties.
We do not classify longer words or words containing zero.

## One five-trit key, three orders

Read $g=s(A+B)$ at 486, 648, 720 and $E=sB-A^2$ at 1134, 1188.
The following all give $(1,0,0,2,1)$ with trigger $s=2$.

| Word | $J/9$ | Normalized sign |
|---|---:|---:|
| `11112111112` | 242 | +1 |
| `12121111122` | 728/3 | −1 |
| `12211212111` | 240 | −1 |

The calculation measures $H=g^7+E^3+g^5E$ directly. Interpreting
its leading term as directed contact uses the [transfer](../paths/README.md)
at $D=81$, $k=9$, with the same sign-dependent suffix and either
ending. These nonzero words stay safe by unit steps from the root.
All measured ties have $\operatorname{ord} E\ge14D$ and resolve
below $45D$ in H. Thus $J=\operatorname{ord}H-18D$ and the normalized
sign is $-\operatorname{lc}(g)\operatorname{lc}(H)$. The script
does not expand the final words or use the clipped graph.

## Why another comparison appears

For general $k$, put $n=27k$, $G=g/t^{54k}$ and $F=E/t^{108k}$.
If $G=u+O(t^{18k})$ with $u\ne0$ and $F=O(t^{18k})$, then over
$\mathbf F_3$

$$
t^{-378k} H \equiv G + uF + t^{-54k} F^3 \pmod{t^n}.
$$

Indeed $G^6=1+O(t^{54k})$ by Frobenius and $(G^5-u)F$ starts
at or above $36k$. Each coefficient at offset $i$ therefore reads
$G_i+uF_i+F_{(i+54k)/3}$ with nonintegral subscripts giving zero.
The next offset is one third as far from $n$. This identity holds
under the two gaps alone. Restricting the search to a short list
of offsets requires additional support information.

Here the measured supports below 243 are contained in
$0,162,216,234,240,242$ for G and the same list without zero for F.
Each successive offset supplies the cube term of the preceding one.
The script compares this rule to direct multiplication on every tie.
In particular the [parent formula](../parent/README.md) now allows
$F_{240}-uG_{240}=sA_{\rm parent,404}$, which is 2 for the first
word above. It vanished at the two smaller scales by divisibility.

On the 211 distinct profiles, seven fixed readings suffice, for
example the first five G slots and the first two F slots.
Five suffice adaptively. All eleven readings are individually
invariant under invertible parameter substitution. Each absolute
degree $m$ is even and $m+3^{v_3(m)}$ reaches at least 729 for g
or 1215 for E. The check enumerates subsets and minimizes worst
child depth over splitting queries, with zero cost at constant
output. The five minimum fixed sets in the replay use zero-based
indices in G then F order. These are costs for this menu only.

## Why exact order cannot repair last-digit recovery

`12221121222` and `12221221111` have trigger 2, identical g through
728, identical E through 1238 and **the same exact E order 1233**.
Their E coefficients at 1239 are 2 and 0. This defeats even the full
intrinsic windows plus exact order. The parent reading in the
[Lean theorem](../formal8/README.md) still distinguishes the two.

At fixed g endpoint 728 and with s supplied, the sharp **raw** E
endpoint on this sample is 1242. The other surviving pair
`21111112122` and `21111212111` agrees through 1241. No invariance
is claimed for the extended raw coefficients.

## Reproduction

Run `python3 -B check.py | diff -u expected.txt -` here with assertions
enabled. [The script](check.py) uses integer ghosts through 1242,
checks every tied parent has orders $(324,486)$ and tests the
parent digit formula. After the spectrum the seven rows count keys
and ambiguous keys for the five readings, the eight including
$V=\min(\operatorname{ord}E/3,412)$, full intrinsic windows with V,
raw E through 1233, 1241, 1242, and intrinsic windows with E order
clipped at 1243. The first row targets signed contact and the rest
target the digit. The exact-order counterexample is checked separately.
