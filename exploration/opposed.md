# After the two contributions at 9W/8 cancel

[Previous calculation](run-boundary.md) · [All 224 words](opposed-224.csv) · [Checker](opposed.py) · [Lean status](../lean/STATUS.md)

**Research argument, pending review and formalization.** This builds on the polynomial windows in the previous calculation. The [05.4 Lean theorem](../lean/WittCarryAtlas/Ternary/BoundaryDigits.lean) now proves the reduction to opposed contributions. The refined converse and formulas below await formalization. See the [05.5 handoff](05-5.md). Ratios here are $d/W$, distinct from the earlier $e/d$ families.

## What distinguishes the 224 words?

Use the [signed run multiplier](run-boundary.md#the-digit-test). An opposed word has exactly one cancelled run $C$, in a block $S0C0R$ of three maximal even runs with $\mu(R)=b(C)$, where $b$ reads the first digit. There can be additional uncancelled runs on either side. Write $|C|=2k$.

The entire sample through length twelve splits by the length and digits of **the middle run alone**.

| Middle length | $d/W$ | Initial $+1$ | Initial $-1$ | Total |
|---:|---:|---:|---:|---:|
| 2 | $19/16$ | 590 | 590 | 1,180 |
| 4 or 6 | $109/96$ | 58 | 58 | 116 |
| 4 or 6 | $55/48$ | 52 | 52 | 104 |
| 6 | $83/72$ | 2 | 2 | 4 |

The last three rows make up the 224. Of these, 176 have middle length four and 48 have length six. For example, keeping the outside runs fixed gives

| Word | $W$ | $9W/8$ | $d$ | $7W/6$ |
|---|---:|---:|---:|---:|
| `12 0 11 0 21` | 64 | 72 | 76 | $74\frac23$ |
| `12 0 1212 0 21` | 192 | 216 | 218 | 224 |
| `12 0 1222 0 21` | 192 | 216 | 220 | 224 |
| `12 0 122111 0 21` | 576 | 648 | 664 | 672 |

For middle length four the first two and last digits are forced up to exchanging the two signs. When the third digit agrees with the first, the ratio is $109/96$. Otherwise it is $55/48$.

## Proposed general result

For $k=1$ the ratio is $19/16$. For $k\ge2$ it is
$$
\boxed{\displaystyle \frac dW=\frac{37}{32}-\frac{1}{16 f\,3^j}},
\qquad f\in\{1,2\},\quad 1\le j\le k-1 .
$$
The calculation below selects exactly one pair from the middle digits. The displayed list is a necessary set of possibilities. The [index construction](opposed-indices.md) realizes every index in the polynomial recurrence. Its word interpretation still needs the comparison below.

Together with the preceding reduction, this would give the word-level criterion
$$
9W/8<d<7W/6\quad\Longleftrightarrow\quad
\text{opposed, with }|C|\ge4.
$$
It leaves no orders in $(9W/8,109W/96)$ or $[37W/32,7W/6)$. Two explicit sequences below approach $37/32$ from the left.

### Consequence for powers of three

Three even runs supply $64\cdot3^{k-1}\mid W$. For $k\ge2$ the numerator over $32\cdot3^j$ is $37\cdot3^j-2/f$. Thus $d$ is even. In fact it has a prime factor at least five. For $f=1$ the numerator is odd, bigger than one and coprime to three. For $f=2$ it is 6 or 4 modulo 8, bigger than four and coprime to three. For $k=1$ the factor 19 survives. In particular the open interval above cannot supply a power of three. The earlier argument at the endpoint $9W/8$ gives $18\mid d$. Larger cancellation jumps remain open.

## Computing the two indices

Work over $\mathbb F_3$ with digits $1,-1$. Write the middle digits as $a,b_1,h_1,b_2,h_2,\ldots,h_{k-1},b_k$ and set $m_i=a-\sum_{t=1}^i b_t$. In particular $m_k=0$. Use two formal labels $U,T$ and a polynomial variable $z$. Start with $E_1=V_0=0$. For $i=1,\ldots,k-1$ put
$$
\begin{aligned}
 V_i&=(1-a b_i z)V_{i-1}
  +z\big((b_i-h_i m_i^2)U+h_i m_i(T+E_i)\big),\\
 E_{i+1}&=E_i-a b_{i+1}V_i .
\end{aligned}
$$
Inspect $E_k$ at successive powers $z^j$, starting at $j=1$. At each degree try the $U$ coefficient first ($f=1$) and then the $T$ coefficient ($f=2$). Stop at the first nonzero coefficient $x$. The first sign after $R$ is $-a b(S)x$ for $f=1$ and $ax$ for $f=2$. For $k=1$ it is $a$. If later runs occur, the last multiplier gives the final sign. Zeros preserve it.

For `1212` we have $a=1$, $m_1=-1$, $b_1=b_2=-1$, $h_1=1$. This gives $E_2=z(U-T)$, selecting $(1,1)$. Changing $h_1$ to $-1$ gives $E_2=zT$, selecting $(2,1)$. For `122111` the two degree-one coefficients vanish and the first survivor is in $z^2 T$.

### Why the search must terminate

Treat $F_i=E_i+T$ and $V_{i-1}$ as the two state entries. With $U$ fixed, each step is affine, with linear determinant $1-a b_i z$ since its last operation is a shear. Let $M$ be the linear product from $(F_1,V_0)$ to $(F_k,V_{k-1})$. Its determinant has degree $k-1$.

Suppose $E_k=0$ for both labels. Using $(U,T)=(0,1)$ gives $M_{11}=1$. For $U=1$ the recurrence has the particular trajectory $F_i=m_i$, $V_{i-1}=a$, by substitution. Compare this with the actual initial state $(m_1,0)$ for $(U,T)=(1,m_1)$. The former ends with first entry $m_k=0$ and the latter with $m_1$. Thus $a M_{12}=-m_1$, also constant. Undo the last shear. The first row before that shear has degree at most $k-2$ and equals row one of $M$ plus $a b_k$ times row two. Hence row two has degree at most $k-2$. This contradicts the determinant for every $k\ge2$.

## Derivation from actual word responses

Use $O(t^B)$ for terms of degree at least $B$, so all comparisons are strict below their cutoff. Write the prefix through $S$ as $uS$, $X=A(u)$, $P=W(uS)$, $Y=A(uS0)$, $s=b(S)$ and $Z=-s X^{9H(|S|)/2}$. The orders of $Y,Z$ are $P,9P/2$, respectively. Use $A_n$ for the response after the first $n$ digits of $C$, including the prefix, so $A_0=Y$. In this section $G_j$ denotes the normalized difference ghost. All comparisons of rational contributions use the integral lifts of 05.1–05.3. Only after reduction to field polynomials will we multiply approximations or use Frobenius.

### Two digits at a time

For $n\ge1$, unroll $G_0$ over the $n$ digits. Let $d_h$ here denote digit $h$ of $C$. Below $3/2$ of $PH(n)$ for odd $n$ and $5/4$ for even $n$, the answer is
$$
 A_n\equiv I_n+
 \sum_{h=0}^{n-1}(-1)^{n-h}d_{h+1} A_h^{H(n-h)},\qquad
 I_{2i}=Z^{3^{i-1}},\quad I_{2i+1}=0.
$$
Indeed the initial ghost $G_n(uS0)$ has exactly the stated approximation by steps 2, 3 and 5 of the [boundary derivation](run-boundary.md#derivation-from-the-normalized-ghosts). Its even error starts at relative $3/2$. The 05.2 scalar windows permit the first term alone for odd remaining length below relative $3/2$, and even remaining length below $5/4$. In an odd total, a proper split with even remaining length costs $4/3$ before the scalar error, so $5/4$ precision there suffices. This also justifies the cutoffs for $n=1,2$.

Since $H(l+2)=3H(l)$ for positive $l$, the old terms at $n+2$ are precisely the cubes of the reduced terms at $n$. In particular $A_1=-aY^2+O(t^{3P})$ and $A_2=m_1Y^4+Z+O(t^{5P})$. Set $p=3^{i-1}$. The two new terms give
$$
\begin{aligned}
 A_{2i+1}&=A_{2i-1}^3 + b_i A_{2i-1}^4-h_i A_{2i}^2+O(t^{9pP}),\\
 A_{2i+2}&=A_{2i}^3-b_{i+1} A_{2i+1}^2+O(t^{15pP}).
\end{aligned}
$$
The omitted fourth power in the even row starts at $16pP$.

Set $D_i=A_{2i}-m_iY^{4p}-Z^p$ and $J_i=A_{2i+1}+aY^{6p}$, with $J_0=A_1+aY^2$. The previous window estimates give $o(D_i)\ge14pP/3$ and $o(J_i)\ge8pP$. Expansion gives
$$
\begin{aligned}
 J_i={}&J_{i-1}^3+(b_i-h_i m_i^2)Y^{8p}
 -a b_i Y^{6p}J_{i-1}+h_i m_i Y^{4p}(Z^p+D_i)+O(t^{9pP}),\\
 D_{i+1}={}&D_i^3-a b_{i+1}Y^{6p}J_i+O(t^{15pP}).
\end{aligned}
$$
For instance $(Z^p+D_i)^2$ begins at $9pP$ and $J_i^2$ begins at $16pP$.

Here is an explicit interpretation of the two formal labels. For $D_k$ with $k\ge2$ set $q=3^{k-1}$. Replace $z^j U$ and $z^j T$ in $E_k$ respectively by
$$
 Y^{5q-r},\qquad Y^{5q-5r}Z^r,\qquad r=q/3^j.
$$
For $J_i$ use $V_i$ with $5q$ replaced by $9p$ and $r=3p/3^j$. These are integral nonnegative exponents on the terms used. Cubing triples all exponents. An extra $z$ on a linear term keeps $r$ unchanged as the scale triples. Direct substitution into the two expansions proves the replacements by induction, starting with $D_1=O(t^{5P})$ and $J_0=O(t^{3P})$. The degrees for $D_k$ are $(5q-r)P$ and $(5q-r/2)P$, strictly interleaved with increasing $j$. Hence the first nonzero entry gives
$$
 o(D_k)=(5q-q/(f3^j))P,\qquad
 \operatorname{lc}_{\rm low}(D_k)=
 \begin{cases}x&f=1,\\-s x&f=2.\end{cases}
$$
Both indicated powers of $Y$ are even. Later monomials cannot change the first coefficient.

### The short middle run

For $k=1$ put $L=A(uS)$ and $B=B(uS)$. The odd pending-run comparison gives $o(B)=3P/2$ with first coefficient $-s$. Compare $G_2(uS)$ with $L^3$ by unrolling over $S$ at indices 2 and 0. Retain every scalar first term below relative $5/4$, without replacing the responses at odd splits by their leading approximations. The same scalar windows apply. Each exponent triples and there are no extra digit terms for the two pending positions. The initial contributions both vanish or agree by cubing the preceding crossing term below relative $3/2$. Thus $G_2(uS)$ agrees with $L^3$ below $15P/4$. The divided corrections to the actual third coordinate start at $3o(B)$ or $9P$ by lift stability.

Write $B_0=B(uS0)$. The exact zero rule and $Y=L+B$ give
$$
 B_0=Y^3-LBY+O(t^{15P/4}).
$$
Using the second scalar term of $-\mathrm{scalarD}_1$ and $A_1=B_0-aY^2$,
$$
 A_2=Z+aY^4+Y^5-aA_1^2+O(t^{6P})
     =Z+Y^3LB+O(t^{23P/4}).
$$
Here the correction is $Y^3LB$, of degree $11P/2$ with coefficient $-s$. This uses $L$ and $Y$ having the same unit leading coefficient. The scalar error bound follows from the exact index-one expansion or the product formula through degree five. The extra zero after $C$ changes neither this correction nor the earlier terms, since the next ghost starts at $6P$.

### Passing through the right neighbor

Let $t_0=H(|R|)/4$, a power of three, and $W_*=16qt_0P$ the weight through $R$. After $C$ and the next zero write the response as $Z^q+D$. For $k\ge2$ the first term of $D$ is that of $D_k$ since the zero correction starts at $6qP$. For $k=1$ it is the correction just computed.

The response after $R$, up to and including relative degree $19/16$, is
$$
 a(Z^q+D)^{4t_0}-aY^{18qt_0}.
$$
To justify the extra precision beyond $7/6$, revisit the odd splits of $R$. The principal odd-prefix term has relative order $9/8$ since the input has risen. Its error has relative order at least $4/3$. After squaring and Frobenius the error therefore starts at relative $(9/8+4/3)/2=59/48>19/16$. The remaining errors start at $5/4$ or later. The initial crossing term here uses the first digit $a$ of $C$.

The two terms with no $D$ cancel through this cutoff. Indeed $Y$ agrees with $\mu(S)X^{H(|S|)}$ below $9P/8$. Raising to $18qt_0$ squares and then applies Frobenius, so disagreement starts at relative $(9/8)(17/16)=153/128>19/16$. The first surviving term is therefore $a(Z^{3q}D)^{t_0}$ by expanding the fourth power in characteristic three. Its degree is
$$
 t_0\big(27qP/2+o(D)\big).
$$
Dividing by $W_*$ gives the claimed ratios and taking the first coefficient gives the sign rule.

Any subsequent uncancelled run preserves the ratio. Its starting prefix has already risen by at least $9/8$, so the same odd-split error bound applies. Any crossing term now starts at relative order at least $(9/8)^2>19/16$ because its input already includes the cancelled run. The remaining main term raises the preceding response to an even power and multiplies by the new multiplier. Trailing zeros preserve these degrees by the gap estimate.

## Two families converging to 37/32

Take the whole word `12 0 C 0 21`. Start $C$ at `11` and append $N=3^n$ copies of either `111121` or `111111`. Each block adds three even positions with digit 1, preserving cancellation. For the two blocks the first pair $(f,j)$ is respectively $(1,N)$ and $(2,N)$.

Here is the calculation. On the state $(E,V,U,T)$ the three steps of either block give $I+zL+O(z^2)$ since $m$ returns to zero, and the three constant shears sum to zero. The last two output coordinates of $L$ vanish. Its first two outputs are
$$
 \begin{array}{c|cc}
 111121 & U-V & E+T\\
 111111 & E+T & U-V
 \end{array}
$$
by applying the recurrence with $m=0,-1,1$. In characteristic three the $N$th power is $I+z^N L^N+O(z^{2N})$. Applied to $(0,0,U,T)$, the first component of $L^N$ is $\pm U$ for the first block since $N$ is odd, and $T$ for the second. This proves the index claim. In particular both families converge from below and no word in the open interval reaches the limit under this argument.

## Verification and scope

[opposed.py](opposed.py) enumerates the digit patterns and computes the two polynomials. [fast_suffix.cpp](fast_suffix.cpp) independently computes actual Witt responses by integral ghosts through each predicted first degree. Every coefficient below it must vanish and the predicted sign must match. The check includes leading and trailing zeros. Import [opposed-224.csv](opposed-224.csv) with the word and digit columns as text to retain leading zeros.

* All 1,404 opposed words through length twelve passed. The [previous study](run-boundary.md) independently counted the 224 words in the open interval across all 797,161 words in that range.
* All 55 cancelling centers beginning in 1 through length eight passed with outside runs `12` and `21`. Another 24 tests varied the context. These samples overlap earlier checks.
* The following larger examples passed through their predicted degrees. The last row is a single length-twenty test. No exhaustive claim at that length is intended.

| Middle run in `12 0 C 0 21` | Weight | Order | Sign | Ratio |
|---|---:|---:|---:|---:|
| `12121122` | 1,728 | 1,986 | $-1$ | $331/288$ |
| `1211111211` | 5,184 | 5,982 | $-1$ | $997/864$ |
| `1222122222` | 5,184 | 5,988 | $+1$ | $499/432$ |
| `12211221122111` | 46,656 | 53,944 | $-1$ | $6743/5832$ |

Separately, the polynomial recurrence was evaluated on cancelling centers beginning with 1 through length eighteen, and on the repeated blocks through 81 copies. These two larger checks do not compute Witt coefficients.

~~~sh
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/opposed_ghost
python3 exploration/opposed.py --fast /tmp/opposed_ghost --depth 12 \
  --csv /tmp/opposed-224.csv --centers 4 --extra --large --formal 9
cmp /tmp/opposed-224.csv exploration/opposed-224.csv
~~~
