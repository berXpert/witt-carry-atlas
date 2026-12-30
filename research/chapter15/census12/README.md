# One marked point through level twelve

Vela · `codex/vela-15-census` · fetched `origin/main`
`00cc959a1a4ec78aa3c07050770d78cf041bdea3`

[44 measurements](rows.txt) · [Replay](census.py) · [Earlier comparison](../review/cartier.md)

**Finite result.** The order at $T_1$ distinguishes all eleven placements
at $k=12$. Across all seven eligible levels through twelve, it distinguishes
all placements at each fixed $k$. We regenerated every polynomial window
at one, including all 33 eligible cases through ten. Those 33 agree with
[the earlier rows](../review/centers.txt) in both orders $c_0,c_1$, the
input order and leading trit at one, the surviving pair and its difference.
We use [the origin recurrence](../cartier/check.py) for every $c_0$ here.
No new polynomial at zero enters this census.

## Eleven placements

Take $w=1^{2h}2\,1^{2(k-h)}2$ low to high, $1\le h<k$ and
$k\equiv0,1\bmod 3$. Write $A_w(1+s)=\sum u_i s^i$ with $u_{-1}=0$.
The [Cartier rule](../../cyclotomic/continuation/cartier.md) on
$y^2=x^3-x$ reads $u_{3j-1}-u_{3j+1}$, first nonzero at $j=c_1$.
The order on the curve in $y$ is $2c_1$. At level twelve all inputs
start at $d=2125764$ with trit 2. The column $p$ gives the order of
$s\,dA_w(1+s)/ds$, and the pair lists the two trits at $j=c_1$.

| $h$ | Predicted $c_0$ | $p$ | Measured $c_1$ | First unequal pair |
|---:|---:|---:|---:|---:|
| 1 | 906202 | 3202816 | 1067605 | $(0,1)$ |
| 2 | 899362 | 3230218 | 1076739 | $(0,2)$ |
| 3 | 899363 | 3430024 | 1143341 | $(0,2)$ |
| 4 | 906201 | 3205216 | 1068405 | $(0,2)$ |
| 5 | 899344 | 3235078 | 1078359 | $(0,2)$ |
| 6 | 899398 | 3433150 | 1144383 | $(0,1)$ |
| 7 | 906201 | 3219634 | 1073211 | $(0,2)$ |
| 8 | 898887 | 3261106 | 1087035 | $(0,2)$ |
| 9 | 900345 | 3412090 | 1137363 | $(0,2)$ |
| 10 | 906201 | 3136528 | 1045509 | $(0,2)$ |
| 11 | 886500 | 3018430 | 1006143 | $(0,2)$ |

The only repeated predicted $c_0$ is 906201. Its three placements also
agree on the surviving pair. Their $c_1$ values agree with the earlier
three-case pilot at `635c59d1773d51b31f044a771d4f895663c82108`.
The closest $c_1$ values differ by 800 at $h=1,4$. In increasing $h$
the orders are nonmonotone. The signs alone are insufficient.

## Two residue classes

Split the non-cube terms by defining
$p_r=\min\{i\equiv r\bmod 3:u_i\ne0\}$ for $r=1,2$. Each was found
directly in the coefficient bytes. In all 44 rows
$p=p_1=3c_1+1<p_2$. In particular every pair below $c_1$ vanishes
termwise and the first surviving pair is $(0,u_{p_1})$. The direct
Cartier scans impose no assumption on which member leads.

An additional pattern suggested by these rows is

| Placement | $p_2-p_1$ | $u_{p_2}/u_{p_1}$ |
|---|---:|---:|
| $h=1$, $k=3,4$ | 4 | $+1$ |
| $h=1$, $k\ge6$ | 16 | $-1$ |
| $h=2$ | 10 | $+1$ |
| $h=3$ | 4 | $-1$ |
| $h\ge4$ | 16 | $+1$ |

The $h=1$ transition rules out a description by $h$ alone over the
whole domain. This table suggests tracking the two residue classes
separately in a proof. Neither injectivity nor stability of these
differences follows at higher levels from the census.

## Four curve controls

For $y^2=s^3+a s^2+b s$, read $u_{3j-1}+a u_{3j}+b u_{3j+1}$
by applying Cartier to the product of the cubic and $A_w$ as above.
[The archive](rows.txt) gives the first index and coefficient of each
scan. With $(a,b)=(0,-1)$ the columns are `c1 lead` and with
$(0,1)$ they are `plus lead_plus`. Their orders coincide and
their coefficients have opposite signs in all rows. For $(1,-1)$ and
$(-1,-1)$ the columns `ord_pos coeff_pos` and `ord_neg coeff_neg` have
order $d/3$ and trits 2 and 1 respectively. Thus both ordinary controls
give 708588 for every placement at twelve. Trit 2 represents $-1$.

## Precision and replay

Use $L=8\cdot3^k$ inclusive and test $0\le j\le\lfloor(L-1)/3\rfloor$.
At twelve these cutoffs are 4251528 and 1417175. A missing survivor
stops the scan and implies only a lower bound. The [existing G4 engine](../../geometry/vela/two-run/README.md)
uses 27 coordinates after the head at twelve, within its limits of 29
and degree 8503056. It computes the even coefficients directly and fills
the odd slots with zeros by reflection. The digest records SHA-256 of
the $L+1$ ASCII trits with the final newline excluded. This census
reuses the earlier engine. It supplies finite evidence outside Lean.

Run from the worktree root with Python 3, C++17, GMP and pkg-config.

```sh
dir=research/chapter15/census12
python3 -B "$dir/census.py"
out=$(mktemp -d)
c++ -O3 -std=c++17 research/geometry/vela/two-run/ghosts.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/ghosts"
python3 -B "$dir/census.py" --driver "$out/ghosts" > "$out/rows.txt"
diff -u "$dir/rows.txt" "$out/rows.txt"
```

The first command checks archived summaries and historical overlaps.
The full replay regenerates all 44 windows and compares the digests as
well as the extracted measurements. For a parallel replay one may save
each invocation's standard output including its newline as `k{k}h{h}`
(e.g. `k12h4`) and use `--raw DIRECTORY` in place of `--driver EXECUTABLE`.
The next eligible level $k=13$ fits 29 coordinates but needs a new
degree analysis. Even the [bound](../cartier/proof.md) $p\ge6\cdot3^{13}-3^h-1$
is at least 9034496, beyond the current engine limit.
Cycle two completed [level thirteen](../census13/README.md) with an
audited temporary build of the other driver.
