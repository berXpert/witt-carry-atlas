# Selecting the last two stems

The [68 pure shifts](../stems/README.md) split into two groups of
34 that have exactly the same possible eight-digit endings. Three
more ternary tests leave two endings in each branch. A cancellation
at degree 80190 then separates the branches.

The comparison throughout this note appends 11211211 and 11221121
to the same eligible twelve-digit stem. Write P for the first
response minus the second. These two words have opposite flags.
The [full census](../twenty/README.md) supplies the separate exclusion
of competitors with other endings and other split positions.

## Digit test

Start with 1202 or 2102. Initialize b = 2 and h, c, j, l, u, v to
zero. For each of the four remaining digit pairs p,q, set
$g=b-p$ and $f=p-qg^2$. Replace the registers simultaneously over
the ternary field by

$$
(b,h,c,j,l,u,v)\gets
(g,h+gf,c+qg^2,j+g(fu+qgh),l+g(fv+qgc),u+f,v+qg).
$$

For the final values put $C=c+1$, $J=j-u-1$, $L=l-v-c$.

| Cumulative condition | Count | Next difference if this test fails after the preceding tests |
|---|---:|---|
| b = 2, h = 1 | 68 | Outside the pure shifts |
| C = 0 | 22 | 79704 |
| J = 0 | 10 | 79866 |
| L = 0 | 4 | 80028 |
| Initial digits 210 | 2 | 80190 |

In the last four rows the indicated difference is the **second**
one. All 68 begin at 78732. The three register tests leave exactly
the pattern 22?121122 after the first three digits. Digit six is
free. The first pair has p = 2 and g = 0, removing q from every
register update.

## Why these tests

Write $d$ for depth, $T=t^{d/12}$, $a=A/t^d$ and
$z=(B-bA^2)/t^{9d/4}$. Fractional powers record positions.
Adapt the [seven-register calculation](../signs/README.md) to
the seeds with fourth digit 2. With a retained through $T^5$
and z through $T^{8/3}$, the two expansions for 2102 are

$$
a=1+uT^4-T^{9/2}+vT^5,\qquad
z=1+hT+cT^2+jT^{7/3}-hT^{5/2}+lT^{8/3}.
$$

For 1202 they are

$$
a=1+T^{3/2}-T^3+uT^4+(1+u)T^{9/2}-(u+v)T^5,
$$
$$
z=-1+hT+hT^{3/2}-(h+c)T^2+jT^{7/3}
 +(j+c)T^{5/2}-(j+l)T^{8/3}.
$$

The length-four integer ghosts give the displayed initial values.
For a pair update use $T'=T^3$ and
$M=f a^4+qg T^3 a^2z$ through $T^5$. The omitted square of the
residual begins at $T^6$. Substitution into
$a'=a^3+T^{12} M$ through $T^{15}$ and
$z'=z^3+gT^3a^3M$ through $T^8$ gives the simultaneous update above.
The positive sign in the h update comes from the constant 1 in a.

At length twelve, $T=t^{54}$. The [bridge polynomial](../forecast/README.md)
for P, divided by $t^{78732}$ and retained through $T^{24}$, is

$$
\left(-a^{27}z^6-T^3 a^{34}z^3+T^6(a^{41}-a^{32}z^4)\right)^3.
$$

Set h = 1. In the parentheses the two branches reduce through
$T^8$ to

$$
\begin{aligned}
210 &: -1+C T^6+J T^7+L T^8,\\
120 &: -1+C T^6-J T^7-(C+J)T^{15/2}+(L+J)T^8.
\end{aligned}
$$

Cubing triples the exponents. The extra fractional term for 120
vanishes whenever the two previous coefficients vanish. Thus the
same tests work on both branches.

## What breaks the tie?

After the three tests there is no change strictly between 80028
and 80190. At 80190 the five contributing terms of P give

| Term | 120 | 210 |
|---|---:|---:|
| $-A^{81}Z^{18}$ | 0 | 1 |
| $-A^{102}Z^9$ | 1 | 0 |
| $A^{123}$ | −1 | 0 |
| $-A^{96}Z^{12}$ | 0 | 0 |
| $-A^{117}Z^3$ | 1 | −1 |
| Total | 1 | 0 |

The two 120 stems change at 78732, 80190, 80352, 80433. The two
210 stems change at 78732, 80352, 80514, 80568. The table explains
the missing second change. To rule out any different route to a
later fourth change **within this comparison**, the
[replay](select_stems.py) computes through degree 80595 for all
352 stems, starting with eight-digit ghosts and pulling both
polynomials back through the two remaining pairs. It checks the
pure-shift test and the reduced formula against those calculations.
For the five-term table it also pushes the eight-digit rows forward
to length twelve. Relative precision grows from 144 to 216 to 432,
sufficient through 80190 by the termwise Frobenius bounds.
The [results](results.txt) give these sharp maxima.

| Stems | Count | Latest fourth |
|---|---:|---:|
| Outside the pure shifts | 284 | 80352 |
| Pure, failed one of C, J, L | 64 | 80244 |
| Passed, 120 | 2 | 80433 |
| Passed, 210 | 2 | 80568 |

Run from the repository root with T pointing to a scratch directory.
The script accepts the Cycle 2 s8 or generates those rows directly
if absent. It uses no twenty-digit ledger.

```sh
python3 -B research/chapter17/last/select_stems.py "$T" | diff -u research/chapter17/last/results.txt -
```

For an additional check on the induction, run
`python3 -B research/chapter17/last/expansions.py "$T"` with the
Cycle 2 ghost files s8, s10 and s12. The script checks both displayed
normalized series term by term at 2, 8, 32, 128 and 512 prefixes
at lengths 4 through 12 by twos, including stems that fail the tests.
