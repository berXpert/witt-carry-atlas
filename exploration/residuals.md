# From the highest term to normalized carry rows

[04f verification](../lean/STATUS.md#milestone-04f-results) · [05.1 handoff](05-1.md) · [Small integer checks](row_checks.py)

**Status.** The [04f proof](../lean/WittCarryAtlas/Witt/Nonvanishing.lean) covers the two word responses $A,B$ at every prime. [Milestone 05.1](../lean/STATUS.md#milestone-051-results) verifies the extension to all coordinates, the arbitrary digit update and the normalized residuals at every prime. The low-degree discrepancy laws remain open. The [04e zero update](../lean/WittCarryAtlas/Ternary/ZeroSymmetry.lean) is already formalized in the ternary case.

## All coordinates of the difference row have a fixed highest term

For a normalized word $w$, let $n=|w|+1$, $y$ be the suffix of the Witt sum starting at $n$, and $r=y-V(y)$. Write $r_j$ for its Witt coordinates, starting at zero. For the proof, lift the input digits to integers with the first digit exactly 1 and padding exactly zero. Compute the sum, suffix and difference over $\mathbb Z[X]$ before reduction.

**Claim.** For every prime $p$ and $j\ge0$, the top term of $r_j$ is $-X^{p^{n+j}-1}$ and the constant term is zero. In fact

$$
\deg(r_j-y_j)\le p^{n+j}-p.
$$

Use the convention $\deg 0=-\infty$ or state the bound as coefficient vanishing. The integral 04f theorem gives the top term of $y_i$ at each $i$, since every suffix input digit is zero. For $j=0$, $r_0=y_0$. Induct on $j>0$ and put $N=p^{n+j}$. The ghost formula $g_j(r)=g_j(y)-p g_{j-1}(y)$ gives

$$
p^j(r_j-y_j)=-p g_{j-1}(y)+
\sum_{i<j}p^i\left(y_i^{p^{j-i}}-r_i^{p^{j-i}}\right).
$$

Every powered term in the sum has degree at most $(p^{n+i}-1)p^{j-i}=N-p^{j-i}\le N-p$. The earlier ghost has degree at most $N/p-1\le N-p$. Cancel the nonzero scalar $p^j$ coefficientwise over the integers. This proves the bound and leaves the top term of $y_j$ unchanged. Reduction preserves $-1$. At $X=0$ the suffix is the zero vector, hence so is the difference row.

For any $j\ge0$ the discrepancy $r_{j+2}-r_j^p$ has the same top term as $r_{j+2}$, since $p(p^{n+j}-1)<p^{n+j+2}-1$. It therefore has finite positive order too. In particular, $C-A^3$, $D-B^3$, $E-C^3$ and $F-D^3$ cannot vanish identically on normalized ternary words. Their **first** surviving terms can still depend on the word. This argument gives no particular low-order multiplier, and imposes no condition on freely prescribed Witt suffixes.

## An integral update for any digit

Let $S$ drop coordinate zero, $A=y_0$, and $[a]$ denote a Teichmüller vector. For an appended digit $b$ the new suffix is $y'=S(y+[b])$ by [the append calculation](../lean/WittCarryAtlas/Witt/Append.lean). Set $r'=y'-V(y')$. No division is needed for the following vector identity over any commutative coefficient ring.

$$
r'=S(r)+T+[A+b]-[b],\qquad T=S([A]+[b]).
$$

Indeed $y=[A]+V(Sy)$ and $V(T)=[A]+[b]-[A+b]$. The same decomposition of $y+[b]$ gives $y'=Sy+T$. From $r=y-V(y)$ we have $S(r)=Sy-y$, proving the formula. Here $S$ is a coordinate shift. The argument uses the decomposition and additivity of $V$, without assuming additivity of $S$.

For $b=0$ the formula reduces to the familiar $S(r)+[A]$. To obtain a scalar recurrence put $\Delta_j=(A+b)^{p^j}-b^{p^j}$. For any vector $z$, $p g_j(Sz)=g_{j+1}(z)-z_0^{p^{j+1}}$. Apply this to $r$ and $[A]+[b]$ in the boxed calculation below.

$$
\boxed{p g_j(r')=g_{j+1}(r)-\Delta_{j+1}+p\Delta_j.}
$$

In $\mathbb Q[X]$ on integral lifts set $a_j=g_j(r)/p^j$ and $F_j(b,A)=\Delta_j/p^j$. Division gives the exact update

$$
a'_j=a_{j+1}-F_{j+1}(b,A)+F_j(b,A).
$$

At index zero $a_0=A$ and $a_1=B+A^p/p$. At $p=3$, $a'_0=B-bA^2+(1-b^2)A$ for the chosen lifts $b=0,1,-1$. This recovers both previously verified branches after reduction.

## Connection to the original residuals

Let $x_i$ be the lifted input digits, $Y$ the integral sum and $U_i=Y_i-x_i$. The suffix starts at $n$ and $U_0=X$. Splitting the ghost at $n$ and using zero padding gives the exact identity

$$
R_j=\frac{X^{p^{n+j}}}{p^{n+j}}-
\sum_{i<n} F_{n+j-i}(x_i,U_i)=\frac{g_j(y)}{p^j}.
$$

Thus $a_0=R_0$ and $a_{j+1}=R_{j+1}-R_j$. A lift of a reduced response chosen coefficientwise may differ from the actual integral response. If $u-v\in p\mathbb Z[X]$, induction by the binomial theorem gives $u^{p^k}-v^{p^k}\in p^{k+1}\mathbb Z[X]$. Hence replacing compatible lifts changes each divided power by an element of $p\mathbb Z[X]$. This gives an additive comparison in $\mathbb Q[X]$ for these expressions. For the later coefficient estimates allow denominators prime to $p$, using coefficient differences in $p\mathbb Z_{(p)}$. Unrestricted multiplication of classes is invalid. For instance $p$ is negligible while $p\cdot(1/p)=1$ survives.

## Exact versus independently chosen lifts

The [formal proof](../lean/WittCarryAtlas/Witt/Normalized.lean) works even
without zero padding. For $Y=x+[X]$, arbitrary cut $n$ and genuine
responses it gives
$$
 R_j=\frac{g_j(S^nY)-g_j(S^nx)}{p^j}.
$$
The second ghost vanishes for the padded experiment. At $j=0$ this
gives $R_0=U_n$ regardless of padding.

For arbitrary arrays $x,u$ of integer polynomials used consistently at
successive cuts, let $R_j,a_j$ denote the expressions at $n$ and use
primes for the cut $n+1$. Splitting off the last summand gives
$R'_j=R_{j+1}-F_{j+1}(x_n,u_n)$. Hence
$$
 a'_j-\left(a_{j+1}-F_{j+1}(x_n,u_n)+F_j(x_n,u_n)\right)
 =\begin{cases}R_0-u_n&j=0,\\0&j>0.\end{cases}
$$
This is [`carryRow_error`](../lean/WittCarryAtlas/Witt/CarryRows.lean).
It needs no agreement hypothesis. With correct representatives the error
is in $p\mathbb Z[X]$. Independently changing either prefix preserves
this congruence by `carryRow_congr`. The coefficientwise version
[`AgreeThrough`](../lean/WittCarryAtlas/Witt/LiftAgreement.lean) compares
rational differences in $p\mathbb Z_{(p)}$ up to an inclusive degree.

## Small full-degree checks

Run `python3 exploration/row_checks.py` with SymPy. The script reconstructs entire integral polynomials by triangular division, checks the high coefficients before reduction and checks the scaled ghost update for every next digit. The last index is inclusive. These computations exercise the claims on small examples.

| Prime | Last index | Coordinates | Discrepancies | Digit updates |
|---|---|---|---|---|
| 2 | 6 | 120 | 26 | 114 |
| 3 | 4 | 58 | 5 | 54 |
| 5 | 3 | 38 | 1 | 35 |
