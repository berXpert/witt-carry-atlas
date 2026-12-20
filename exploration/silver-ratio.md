# The silver ratio and consecutive zeros

[Descending pairs](descending.md) · [04f](nonvanishing.md) · [Experiment](zero_tail.py) · [Zero gaps](../ternary/transitions/zero-gaps.md)

Start with a ternary word $w$ of finite orders $d>e>0$. Let $(d_g,e_g)$ denote the orders at $w0^g$. Here $e$ always means $e_0$.

## What the first zero remembers

The [04c result](../lean/WittCarryAtlas/Ternary/ZeroPrediction.lean) proves $d_1=e$. It identifies the exact condition for the combined prediction $e_1=d+2e$ and initial coefficient $-A_d$, namely $\operatorname{ord}C>d+2e$. This condition remains open for arbitrary reachable descending words. The arithmetic below needs only the order prediction.

$$
\binom{d_1}{e_1}=M\binom{d}{e},\qquad
M=\begin{pmatrix}0&1\\1&2\end{pmatrix}.
$$

The matrix has determinant $-1$ and eigenvalues $1\pm\sqrt2$. It is reversible over the integers. From a child $(a,b)$ the predicted parent is $(b-2a,a)$. In particular $\gcd(e,d+2e)=\gcd(d,e)$, so the first zero preserves the scale of the unreduced pair.

There is a second arithmetic test. Define

$$
Q(d,e)=e^2-2de-d^2=(e-d)^2-2d^2.
$$

Multiplication by $1+\sqrt2$ sends $(e-d)+d\sqrt2$ to $(d+e)+e\sqrt2$. Its norm is $-1$, hence $Q(e,d+2e)=-Q(d,e)$. Conversely, once $d_1=e$ is known, this sign reversal **characterizes the predicted second order** among nonnegative integers. Indeed

$$
Q(e,y)+Q(d,e)=(y+d)(y-d-2e).
$$

The sign of a polynomial coefficient is a separate question. This test recasts the order prediction and gives no independent proof of the auxiliary bound.

## Why repeated zeros do not approach the silver ratio by this rule

Writing $r=e/d$, the matrix acts by $r\mapsto 2+1/r$. Its positive fixed point is $1+\sqrt2$. Our input has $0<r<1$, so one predicted step sends it above 3. Now $d_1<e_1$, and the [unequal-order zero rule](../lean/WittCarryAtlas/Witt/ZeroBranch.lean) forces $d_2=d_1=e$. A second matrix step would give $d_2=e_1>3e$. The contradiction is already in the first coordinate.

For 1022, the first transition is a verified witness. The quadratic form changes from $-337$ to $337$. The next rows below are integer-ghost calculations.

| Appended zeros | Word | Pair | Ratio | GCD |
|---:|---|---|---|---:|
| 0 | 1022 | $(13,12)$ | $12/13$ | 1 |
| 1 | 10220 | $(12,37)$ | $37/12$ | 1 |
| 2 | 102200 | $(12,36)$ | $3$ | 12 |
| 3 | 1022000 | $(12,60)$ | $5$ | 12 |
| 4 | 10220000 | $(12,84)$ | $7$ | 12 |

The first step retains enough information to recover 13 from $37-2\cdot12$. The pair at the second step in this example retains only the scale 12.

## What replaces the matrix?

**Observed pattern.** Let $\beta=[X^e]B(w)$. The [selected descending words](descending.md#how-we-selected-and-checked-the-words) suggest the following prediction for $g\ge2$.

$$
d_g=e,\qquad e_g=(2g-1)e,\qquad [X^{e_g}]B(w0^g)=(-1)^g\beta.
$$

If it holds, the ratio increases by 2 each time. The matrix from then on would be the shear $\left(\begin{smallmatrix}1&0\\2&1\end{smallmatrix}\right)$ with both eigenvalues 1. The open problem is to establish the required input bounds for reachable words.

The [fourth-coordinate calculation](fourth-coordinate.md) gives a separate criterion for the second zero and a candidate explanation of its coefficient.

## A sufficient condition for the odd multiples

**Conditional argument on paper.** Write $r^{(g)}$ for the Witt difference row at gap $g$, with first entries $A_g,B_g,C_g,\ldots$. Let $S$ remove coordinate zero and $[a]$ denote a Teichmüller vector. Then

$$
r^{(g+1)}=S(r^{(g)})+[A_g].
$$

Indeed the underlying suffixes satisfy $y_g=[A_g]+V(y_{g+1})$ and $r^{(g)}=y_g-V(y_g)$. Substitution gives $r^{(g)}=[A_g]+V(r^{(g+1)}-[A_g])$. This uses the coordinate decomposition of a Witt vector and additivity of Verschiebung.

Suppose at gap 2 we know $d_2=e$, $e_2=3e$, the initial coefficient of $B_2$ is $\beta$, and

$$
\operatorname{ord}r^{(2)}_k>(2k+1)e\quad(k\ge2).
$$

Then the displayed odd-multiple law follows for every later gap. To prove it, maintain the stronger induction hypothesis

$$
\operatorname{ord}r^{(g)}_k>(2g+2k-3)e\quad(k\ge2).
$$

1. The first coordinate updates by $A_g+B_g$, preserving the term at degree $e$. The second updates by $C_g-A_gB_g(A_g+B_g)$. The product has order $(2g+1)e$ and the same initial coefficient as $B_g$, since the nonzero initial coefficient of $A_g$ squares to 1. The strict bound on $C_g$ makes the minus sign decisive.
2. In coordinate $k\ge2$, the input $r^{(g)}_{k+1}$ already satisfies the next strict bound. The remaining addition polynomial is homogeneous of weight $3^k$ with weight $3^j$ on coordinate $j$. This follows recursively from the integral Witt ghost identities. Each remaining monomial contains at least one shifted input since adding $[A_g]$ to zero has no higher coordinates.
3. Pick a shifted factor $r^{(g)}_{j+1}$ of largest index $j<k$ in that monomial. Its order is at least $(2g+2j-1)e$, strictly greater for $j\ge1$. All other factors have weight at most $3^j$ and order at least $e$. There must be at least $3^{k-j}-1\ge2(k-j)$ of them, counting multiplicities. For $j=0$ this last inequality is strict since $k\ge2$. Thus every such monomial has order strictly above $(2g+2k-1)e$, as required.

At gap 2 the bounds for $k=2,3$ read $o(C_2)>5e$ and $o(r^{(2)}_3)>7e$, with $o$ denoting order at zero. These are precisely the two bounds needed for gaps through 4. An earlier draft used an unnecessarily strong bound two units of $e$ higher and incorrectly described it as tested. Each additional gap requires one more starting coordinate. The unrestricted starting inequalities and the gap-2 second order and sign are research targets.

## Finite evidence

All 960 distinct sampled words passed the order, coefficient and arithmetic checks through four zeros, including the two higher-coordinate bounds at gap 2. The 18 distinct first-zero ratios ranged from $217/72$ to $317/96$. Every ratio at gaps 2, 3 and 4 was respectively 3, 5 and 7. In a separate check, 1022, 2011, 101022 and 102011 followed the same order and sign pattern through nine appended zeros. These are finite computations outside Lean.

## Reproduce the finite check

Run `python3 exploration/zero_tail.py --jobs 4` at the repository root with Python 3.10 or newer. The script uses the recorded $e$ to choose a cutoff $7e$ and recomputes the responses by integer ghosts through four appended zeros. It checks the first-step arithmetic, the predicted orders and signs, and the two gap-2 bounds on coordinates 2 and 3. Vanishing through the cutoff supplies a lower bound only. The sample selection is inherited from 04c and excludes many overflow cases.
