# Two ordinary resonances and a permanent obstruction

Cycle 30 · Vela · Base 00cc959a1a4ec78aa3c07050770d78cf041bdea3

[Local tests](local.md) · [Checks](test.cpp) · [Results](results.txt)

**Written result.** There is a two-dimensional linear test that rules
out the ordinary delay threshold on an entire tree of unit pairs.
In the [Cycle 29 data](../converse29/README.md) it applies to 272
prefixes of length twelve and 2,272 of length thirteen. Each exclusion
allows **arbitrarily many** further unit pairs and either choice at
every digit. Other prefixes can have rank one, and both resonances can
pass on formal inputs. The all-length high-stem converse C16.115 is open.

## The two coordinates

Work over the ternary field before a first
[exceptional zero](../../../exploration/growth.md). Use the
[ordinary comparison](../converse29/ordinary.md) at $z$, a word
ending in at least two units with $m=d(z)$ and $e(z)\ge2m$. Write
$$
 M=A(z),\quad H=B(z),\quad \sigma=\operatorname{lc}M,\quad
 \tau=[t^{2m}]H,\quad J=H-\tau M^2,\quad j=o(J).
$$
Thus $j$ is the delayed child depth at a tie and $e(z)$ otherwise.
Assume $3j\ge7m$ throughout the linear test.
In the Laurent series field in $t^{1/2}$ take
$$
 T^2=\sigma M,\qquad X=1/T,\qquad
 U=J/M^2,\qquad Y=U/T=J/T^5.
$$
Choose leading coefficient one for $T$. The square root of the unit
part then exists uniquely by solving successive coefficients.
Here $X$ has pole order $m$ in the half-variable, $Y$ at most $m/3$.
Use lowercase $x,y$ for their principal parts, retaining only the
strictly negative exponents. Let $F$ act by cubing. This use of $F$
is separate from the high-side response.

For units $a,b$ let $s=zab$, $c=\tau-a$, $k=a-bc^2$.
Use primes for data at $s$. Then $m'=3m$, $\sigma'=\sigma$,
$\tau'=c$, $3j'\ge7m'$ and
$$
 \boxed{
 \begin{pmatrix}x'\\y'\end{pmatrix}
 =
 \left(FI+\sigma\binom{1}{c}\begin{pmatrix}k&bc\end{pmatrix}\right)
 \begin{pmatrix}x\\y\end{pmatrix}.}
$$
In particular this includes the delayed first step $c=0$ where
$s$ is above a tie, meaning $e(s)>2d(s)$. Such a word can still be
extended by more pairs.

## Derivation

Use $O(r)$ for order at least $rm$ in $t$. Put
$R=C(z)-M^3$, $\rho=R/M^3$, and $N=A(za)=M^2(c+U)$.
The ordinary comparison gives $\rho=O(3/2)$, including the
auxiliary 27th power when $z$ ends in exactly three units.
The [pair update](../unitstates/README.md) retaining $R$
in the first coordinate gives
$$
 \begin{aligned}
 A(s)&=M^3(1+L),\\
 L&=M(k+bcU-bU^2)+M^2+\rho+O(3),\\
 B(s)&=N^3+bN^4+O(9).
 \end{aligned}
$$
Indeed the estimates use only $o(N)\ge2m$, $e(za)=3m$ and
$W_1(z)\ge9m$, so they also cover $c=0$.
These give the stated leading data. Since $o(U)\ge m/3$
and $L=O(1)$, the new normalized excess is
$$
 U'=(c+U)^3(1+bM^2(c+U))(1+L)^{-2}-c+O(3)=O(1).
$$
Thus the hypothesis on $j$ propagates. Since
$T'=T^3\sqrt{1+L}$, expand $(1+L)^{-1/2}=1+L+O(2)$
and $(1+L)^{-2}=1+L+O(2)$ in characteristic three.
In $X',Y'$ the factor $T^{-3}$ only retains weights below $3/2$
in these numerators. The terms $MU^2,M^2,\rho$ all disappear.
The remaining expressions are
$$
 X'=X^3+\sigma(kX+bcY)+O(0),\qquad
 Y'=Y^3+\sigma c(kX+bcY)+O(0).
$$
This proves the recurrence. The strict cutoff matters for $\rho$.

## What cannot disappear

As in the [principal-part calculation](../../../exploration/stem-rays.md),
group the pole orders by writing $d=l3^v$ with $3\nmid l$.
In row $l$ record a coefficient at pole $d$ as the coefficient
of $F^v$. This represents each principal part as a finite column
over $\mathbb F_3[F]$. Take ranks over the rational function field
$\mathbb F_3(F)$. The transition has determinant
$$
 F(F+\sigma(k+bc^2))=F(F+\sigma a)\ne0.
$$
Hence the rank of the two columns is invariant. For the given
prefix, the row containing the leading pole of $X$ is a pivot.
A single nonzero minor with that row certifies rank two.

When $c\ne0$ the word $s$ is a tie, with delayed sign $c$.
Its delayed response $E=A(sc)$ equals $J'$. For rank two
we always have $y'\ne0$, so
$$
 o(E)<5m'/2=15m/2<9m.
$$
This excludes high by the [ordinary criterion](../highroot/README.md).
The same applies at every subsequent pair. In particular it
rules out any ordinary high stem on these paths even if intermediate
steps decline to make a tie. The conclusion concerns extensions by
unit pairs only. It makes no claim after inserting another zero.

At $3j=7m$ a first delay reaching $9m$ would need $b=-a$.
Then $c\ne0$ and $y'=0$ amounts to the exact polynomial test
$$
 (F-\sigma a)y=\sigma ac\,x .
$$
Consequently $x$ must be divisible row by row by $F-\sigma a$.
At $2j=5m$, $y=0$ already, so the rank test alone cannot
exclude that resonance. The [local square comparison](local.md)
tests much further into the positive powers there.

## Replay and scope

At both prefix lengths use the rows selected by the
[Cycle 29 ordinary driver](../converse29/ordinary.py).
They include all resonant $z$, with leading zeros retained.
Cycle 29 checks safety on the atlas, and extension solely by units
cannot encounter a new exceptional zero. The present replay makes
no new atlas levels.

| Prefix length | $7/3$ prefixes | Rank two | $7/3$ sign choices | $y'=0$ | Above-tie prefixes passing the $7/3$ cube test |
|---|---:|---:|---:|---:|---:|
| 12 | 25,552 | 272 | 30,124 | 5,368 | 0 of 4,572 |
| 13 | 93,920 | 2,272 | 112,600 | 19,152 | 0 of 18,680 |

Each sign choice here fixes $b=-a$ after taking any fast first
sign $a$. The tests in the last two columns are independent filters.
For $5/2$ take $b=a$. After the leading-sign test, the square
comparison with zero auxiliary term excludes all 4,970 and 17,358
remaining such choices, respectively. There are separately 8,860 and
26,868 choices with the short auxiliary correction that pass the
sign filter. These still require the corrected calculation. The
[previous delayed-order check](../converse29/results.txt) covers
every branch at both lengths, including those that pass the
principal-part or sign filter.

From the repository root run with Python 3.10+, C++17, assertions
enabled, and the retained prefix files from the previous
[replay](../converse29/replay.sh) in the directory named by PREFIX.
To regenerate the two files only, use the commands below with GMP
and atlas1 through atlas13 in the directory named by ATLAS.

    set -eo pipefail
    D=research/chapter16/resonance30
    OLD=research/chapter16/converse29
    PREFIX=$(mktemp -d)
    c++ -O3 -std=c++17 "$OLD/jets.cpp" -lgmpxx -lgmp -o "$PREFIX/jets"
    for n in 12 13; do
        python3 -B "$OLD/ordinary.py" "$ATLAS" "$PREFIX/jets" "$n" > "$PREFIX/prefixes$n"
    done

For either source of the prefix files run

    set -eo pipefail
    D=research/chapter16/resonance30
    scratch=$(mktemp -d)
    c++ -O3 -std=c++17 "$D/test.cpp" -o "$scratch/test"
    {
        for n in 12 13; do "$scratch/test" "$n" < "$PREFIX/prefixes$n"; done
        python3 -B "$D/formal.py"
    } | diff -u "$D/results.txt" -

The [checker](test.cpp) represents $1/T$ by removing its leading
pole and solving $r=(\sigma M/t^m)r^3$ with $r_0=1$.
The same series to the fifth power gives the multiplier for $Y$.
All polynomial products have reduced digits and at most 16,384
summands per coefficient. These are finite checks and paper results.
There is no new Lean proof.
