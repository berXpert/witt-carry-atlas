# Arbitrarily deep binomial cancellation on every D1 ray

**Original research note; updated verification status.** Base `d59c29b1382b631816a6e07f705669aae80b333f`. The [D1 theorem](../../../../lean/WittCarryAtlas/Ratios/Realization.lean), the [prescribed signed cancellation statement](../../../../lean/WittCarryAtlas/Binomial/Prescribed.lean), the [signed 8/7 families](../../../../lean/WittCarryAtlas/Binomial/Families.lean) and the [exact identity classification](../../../../lean/WittCarryAtlas/Binomial/Identity.lean) are formalized; see [milestones 12.1–12.4](../../../../lean/STATUS.md#milestone-123-results) for precise coverage and recorded build evidence. Other arguments and examples in this note retain their stated research/finite scope. No priority claim is intended.

## Statement

Use the [normalized experiment](../../../../lean/WittCarryAtlas/Witt/Experiment.lean) over $\mathbb F_3[t]$, with $o=\operatorname{ord}_{t=0}$ and $o(0)=\infty$. Write $A=A_w$, $B=B_w$, $d=o(A)$, $e=o(B)$.

**Claim.** Fix relatively prime integers $a\ge b>0$, either $\lambda\in\{1,-1\}$ and any positive integer $H$. There exists a nonempty finite ternary word with
$$
be=ad,\qquad ad+H\ \le\ o(B^b-\lambda A^a)\ <\infty .
$$
In particular we can hold the binomial exponent pair $(a,b)$ and sign $\lambda$ fixed while varying the Witt word so the *absolute additional* order grows without bound. This does not imply unbounded relative excess $J/d$. The scale of $(d,e)$ varies. This leaves the exact set of attainable excesses and its behavior at a prescribed scale open.

The main construction on $1<e/d<2$ appends `0ii0cc`, where $i,c$ independently equal $1$ or $-1$ (digit `2`). It multiplies both orders by 18. Up to a quantified cutoff it raises the two normalized units to the 18th power, so small excesses multiply by **9**. Sections 4–5 give other constructions at the endpoints and above two.

## 1. Exact test on any word

Write $A=\alpha t^d U$, $B=\beta t^e V$, with $U(0)=V(0)=1$. For nonzero $\lambda$ the order is $\min(be,ad)$ unless both $be=ad$ and $\lambda=\beta^b/\alpha^a$. With this sign the excess is
$$
J_{a,b}=o(V^b-U^a)=o(V^b/U^a-1).
$$
Thus $J\ge h$ exactly when $V^b=U^a\bmod t^h$. The first coefficient test is $bV_1-aU_1$, in the field. For any $j$ the test is
$$
\sum_{k=1}^j \binom bk [t^j]\,(V-1)^k -
\sum_{k=1}^j \binom ak [t^j]\,(U-1)^k .
$$
The first nonzero test gives the exact excess. This avoids dividing by $j$ in characteristic three. In particular, `121` and `122` both have $(d,e,\alpha,\beta)=(6,12,-1,-1)$. For $B+A^2$ their excesses are 2 and 3. Even the signed order pair is insufficient.

For $g>0$,
$$
J_{ga,gb}=3^{v_3(g)}J_{a,b}
$$
with the matching sign raised to $g$. This follows from Frobenius and the nonzero linear term of a power prime to three, as in the [common series note](../../../../ratios/common-series/common-series.md). For an even common factor only $+1$ can cancel. For an odd common factor either sign can be prescribed using the claim.

### Exact identity is exceptional

Assume natural $a,b$ with $b>0$ and $\lambda\in\mathbb F_3^\times$. Without these restrictions, $a=b=0$, $\lambda=1$ is an identity on every word. See the [formal classification](../../../../lean/WittCarryAtlas/Binomial/Identity.lean).

Let $n=|w|+1$, $D=(3^n-1)/2$, $E=3D+1$. The [top terms](../../../../lean/WittCarryAtlas/Witt/Nonvanishing.lean) have degrees $2D,2E$ and coefficients $-1$. By [reflection](../../../../geometry/three-points.md), $A,B$ are invariant under $t\mapsto-1-t$. Indeed $[1]+[t]-[1+t]=[1]+[t]+[-1-t]$ is invariant, and adding back $[1+t]$ inserts only coordinate zero after the fixed tail has been included. Thus the orders at $-1$ are $d,e$ too. In particular $d\le D$ and $e\le E$.

An identity forces $bE=aD$ as well as $be=ad$. Since $\gcd(D,E)=1$, this requires $(d,e)=(D,E)$. Then $A=-(t(t+1))^D$. Evaluating at 1 forces $w$ to consist entirely of ones and $D$ to be odd. Indeed in balanced ternary $1+1=-1+3$ and only a digit 1 propagates the carry, so the terminal value at 1 is 1 on all-ones words and 0 otherwise. Thus $n=2k+1$. If $k\ge1$, appending 1 gives $B-A^2$ of order $\min(E,2D)=2D$. The [odd run law](../../../../lean/WittCarryAtlas/Ternary/RunLaw.lean) gives $2\cdot3^k$ instead, a contradiction. For $k=0$ the empty word has $A=-t-t^2$ and $B=-A^4$ by the first two Witt carries. This gives precisely the identities $a=4b,\lambda=(-1)^b$ there.

For all nonzero residuals reflection also gives the finite stopping bound
$$
o(B^b-\lambda A^a)\le\max(bE,aD).
$$
This degree bound can be very large. Using normalized units needs only $A,B$ through $d+j,e+j$ to detect an excess $j$.

## 2. Carry estimates used below

Call a word safe when no prefix ends with a zero appended at a unit-ending pair $d=e$ where the new first order is at least $3d/2$. See [safety](../../../../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean). We use only safe constructed words, with no assumption of global safety. A unit means a nonzero digit.

For each $1<r<2$ the [D1 construction](../../../../lean/WittCarryAtlas/Ratios/Interpret.lean) supplies a safe unit-ending seed. Here is the extra safety check. Start from `121`. In the [blocks](../../../../lean/WittCarryAtlas/Ratios/Blocks.lean) the prefix zeros follow inputs of ratio greater than one, including each intermediate `01` ending at a tie of ratio two. In the left arm the zero following the repeated signs has parent orders $(6M,6M)$ and new depth $\tau<8M<9M$ by [Wing.pair and Wing.left](../../../../lean/WittCarryAtlas/Ratios/Fork.lean). The last zero follows $(2\tau,18M)$ or [$(10M+\tau,18M)$](../../../../lean/WittCarryAtlas/Ratios/Right.lean), with $6M<\tau<8M$. Both are strict. In the [lower interval](../../../../lean/WittCarryAtlas/Ratios/UnitRange.lean) the extra `011` follows a strict ratio above one. The endpoint `12011` is safe as well.

Let $C$ be the third difference coordinate. Write $O(N)$ for order at least $N$ with strict comparison below $N$. In the next formulas $w$ is safe, unit-ending and $e>d$. Put $Z=w0$, $x=A_Z=A+B$, $j=B_Z$, $K=j-x^3$. The [five row windows](../../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean), [auxiliary cube](../../../../lean/WittCarryAtlas/Ternary/GapCoefficients.lean) and [shift to C](../../../../exploration/scale-nine.md) give
$$
\begin{aligned}
C_w &= A^3+O(\min(9d/2,3e)),\\
j &= C_w-ABx,\qquad o(j)=3d,\\
K &= -ABx+O(\min(9d/2,3e)),\\
C_Z &= B^3+O(\min(9e/2,9d)).
\end{aligned}
$$
Indeed the comparison in row zero uses $P=\min(3d,2e)$, and in row one $Q=\min(2d,e)$. The shift to $C_Z$ stops also at $3o(j)=9d$.

Write $I=Zi$ and $S_i(w)=Zii$ for a sign $i$. The [unit formulas](../../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean) give
$$
A_I=j-i x^2,\quad B_I=C_Z+i x^4+O(5d),\quad
A_{S_i}=C_Z-x^2 K-i j^2+O(7d).
$$
Here $o(A_I)=2d$, $o(B_I)\ge\min(3e,4d)>3d$. Applying the row-zero estimate at $I$ and the unit update gives
$$
B_{S_i}=A_I^3+O(8d)=-i x^6+O(8d).
$$
These estimates retain all terms needed in the endpoint cases too.

## 3. Two repetitions preserve the slope and magnify the excess

For $d<e<2d$, define $f\simeq_h g$ to mean that $g$ is nonzero and $o(f-g)\ge o(g)+h$ for $h>0$. The preceding formulas give
$$
A_{S_i}\simeq_{\min(3e/2,\,4d-2e)} B^3,\qquad
B_{S_i}\simeq_{\min(3(e-d),\,2d)} -i A^6.
$$
For the first estimate $o(K)\ge 2d+e$ and $6d-3e\ge4d-2e$. For the second use $(A+B)^6=(A^3+B^3)^2$. The new orders are $(3e,6d)$ and the new ratio is $2d/e$, still strictly between one and two. Safety persists since each appended zero follows unequal orders.

Apply $S_c$ next. For $T=S_c\circ S_i$ and $L=\min(9(e-d),6(2d-e))$,
$$
\boxed{A_T\simeq_L-i A^{18},\qquad B_T\simeq_L-c B^{18}.}
$$
In fact the first error has relative order at least $\min(9(e-d),6d,9d,12(e-d))$. The second has relative order at least $\min(9e/2,6(2d-e),9(2d-e),6e)$. Both dominate $L$. This uses the factor three on relative precision under cubing or taking a sixth power.

Consequently $(d_T,e_T)=(18d,18e)$ with arbitrarily assigned signs $(-i,-c)$. After normalization,
$$
J(Tw)\ge\min(9J(w),L),\qquad
J(Tw)=9J(w)\quad\text{if }9J(w)<L .
$$
The exact part follows from $V^{18b}-U^{18a}=(V^b-U^a)^9(V^b+U^a)^9$ and $2\ne0$. At equality the estimate alone does not exclude further cancellation. The strict regime persists since $L$ grows by 18. For any sequence of choices and $n\ge1$,
$$
J(T_n\cdots T_1w)\ge 9^{n-1}\min(9J(w),L(w)).
$$
The last pair of signs can realize either $\lambda$ since at least one of $a,b$ is odd.

**Exact example.** For `10220011` we have $(63,72,-1,-1)$ and $J=1$ for $B^7+A^8$. Indeed the relative linear coefficients of $A,B$ are $1,0$. Here $L=81$. Appending `011011` $n$ times gives
$$
(d_n,e_n)=18^n(63,72),\quad o(B_n^7+A_n^8)=504\cdot18^n+9^n.
$$
The absolute excess grows while $J_n/d_n=1/(63\cdot2^n)$ tends to zero. Changing the last `011` to `022` instead realizes the same excess for $B^7-A^8$ when $n\ge1.

## 4. Both signs at the endpoints and up to three

Use families with $d\to\infty$, constant ratio, and both normalized units tending to 1 in the $t$-adic topology. Equivalently, each polynomial agrees with its first monomial for a relative window of length tending to infinity. We call this length the gap, taking the smaller of the two lengths. Section 3 supplies such families for every $1<r<2$ with both leading signs independently prescribed. Indeed a gap $h$ becomes at least $\min(9h,L)$, starting with $h=1$. Below, fixed products and powers preserve diverging gaps. So do sums when the leading coefficients survive and all higher competing orders are separated by a positive constant times $d$.

**Ratio two.** Start from `1`, a tie with $d=2$ and $\beta=1$. Append the digit $-\beta$ and then 1. After the first digit,
$$
P=B+\beta A^2,\qquad Q=A^3+O(4d),
$$
with orders $(2d,3d)$ and first signs $(-\beta,\alpha)$. After the second the responses are $A^3+O(4d)$ and $P^3+O(8d)$ by the row-zero and unit estimates. Thus $d$ triples and $\beta$ reverses. The gap becomes at least $\min(3h,d)$, which diverges under iteration. This supplies both signs for $B-\lambda A^2$ on subsequences. The stronger guess $h_n\ge3^n$ from this seed fails already at `121`, whose $A$ has a relative term at 2. The proved bound from step one is $2\cdot3^{n-1}$.

**Ratios strictly between two and three.** Start with $r=2s/3$ for target $s\in(2,3)$. Apply $S_i$ then one unit. By Section 3 the intermediate orders are $(3e,6d)$. The final first response starts as $B_{S_i}$ since $6d<6e$. The second starts as $A_{S_i}^3$ since $9e<\min(27e/2,18d,12e)$ by the row-zero and unit estimates. Hence the orders are $(6d,9e)$ and signs $(-i,\beta)$. Both signs can be chosen and the gaps diverge.

**Ratio one.** Use the Section 2 formulas through degree $6d$, with a further diverging gap whenever the inputs have diverging gaps. If $e=2d$, the terms $C_Z,-x^2K,-i j^2$ have coefficients $\beta,\beta,-i$ at $6d$. Their leading monomials are followed by diverging gaps since $K=-ABx+O(9d/2)$ and $j=A^3+O(4d)$. Taking $i=\beta$ gives signs $(\beta,-\beta)$ at $(6d,6d)$. For the other sign take a unit-ending family at $e/d=9/4$ from the preceding paragraph. Now $o(C_Z)>6d$, $o(K)>4d$, both with linear margins, so the signs are $(-i,-i)$ at the same pair of orders. This proves both choices for $B-\lambda A$.

**Ratio three, positive sign.** Append one zero to the ratio-two family. The first terms of $x,j$ come from $A,A^3$ and have diverging gaps.

**Ratio three, negative sign.** Use the positive-trigger subsequence at ratio two, so $\beta=i=1$. Put $I=w01$, $S=w011$ as above. We have $(d_S,e_S)=(6d,6d)$ and signs $(1,-1)$. We claim
$$
C_S=A_S^3+O(20d).
$$
The strict row-zero comparison alone stops too early at this equality. Here are the divided powers explicitly. Use [normalized ghosts](../../../../exploration/residuals.md) $a_j$ with signed coefficient lifts, and $\phi f=f(t^3)$. Work additively modulo $3\mathbb Z_{(3)}$ through every degree below $20d$. By [Range.shift_one](../../../../lean/WittCarryAtlas/Ratios/Drift.lean), $a_3(I)\equiv\phi a_1(I)$ below $\min(12e,21d)=21d$. By [delta_two_window](../../../../lean/WittCarryAtlas/Ternary/CollisionAux.lean) and $o(A_I)=2d$,
$$
a_2(S)\equiv \phi a_1(I)-\widetilde A_I^6.
$$
Here tildes denote integral lifts. On the left subtract $\widetilde B_S^3/3$ to read $C_S$, since $\widetilde A_S^9/9$ starts at $54d$. On the right $a_1(I)=\widetilde B_I+\widetilde A_I^3/3$ modulo negligible terms. From the unit estimate $B_S=A_I^3+O(8d)$ we may use a lift of $B_S$ equal to $\phi\widetilde A_I$ below $8d$. Its cube agrees with $(\phi\widetilde A_I)^3$ below $2(6d)+8d=20d$ even before division. Changing a lift by a multiple of three changes its divided cube by a multiple of three. Thus the divided terms cancel, leaving $B_I^3-A_I^6=A_S^3$ as claimed. Appending one unit to $S$ gives first response $B_S+O(12d)$ and second $A_S^3+O(20d)$. The signs are $(-1,1)$ at $(6d,18d)$ with diverging gaps.

## 5. Higher slopes by zero tails

Write the target as $s+2g$ with $3\le s<5$ and integer $g\ge0$. For $3<s<5$ take a family at ratio $s/3$ with freely chosen signs. After two zeros the orders are $(d,3e)$ with signs $(\alpha,\beta)$. Each further zero preserves the first sign, increases the second order by $2d$ and reverses its sign. This gives both coefficients for the reduced target. For $s=3,g\ge1$ first target 5 and then append $g-1$ zeros. Ratio two yields 5 after two zeros with signs $(\alpha,-\alpha)$. Ratio $5/3$ with $\beta=-\alpha$ yields 5 with signs $(\alpha,\alpha)$. This covers both signs for each odd integer at least five.

Here are details that ensure the [tail laws](../../../../lean/WittCarryAtlas/Ratios/Tails.lean) also preserve diverging gaps. For $1<e/d\le2$, after two zeros the first response is $x+j$ and the second is $C_Z-xj(x+j)$. Thus it is
$$
B^3-A^5 + O\big(\min(9e/2,9d,4d+e,\,2d+\min(9d/2,3e))\big).
$$
The error lies strictly above $m=\min(3e,5d)$ by a positive multiple of $d$ at each fixed input slope. In the equality case used above the coefficient is $\beta-\alpha=\alpha$.

For later zeros use $R_j=a_j-\widetilde A^{3^j}/3^j$ at the *current* word, so $R_1$ reads $B$. Immediately after two zeros the rows $R_j$, $j\ge2$, vanish modulo negligible terms below
$$
\min((2j+1)e,(2j+5)d).
$$
For $2e<3d$ apply [low_rows](../../../../lean/WittCarryAtlas/Ratios/LowRows.lean) before the zeros. For $2e\ge3d$ use [higher_low](../../../../lean/WittCarryAtlas/Ternary/ZeroBounds.lean). The two shifts subtract terms starting at $(3^{j+1}-1)d+e$ and $(3^j-1)d+3d$, both at least $(2j+5)d$ for $j\ge2$. In particular these rows vanish below $m+2(j-1)d+h$ for $h\le\min(d,e-d)$, reducing $h$ if needed to the available gaps of the two responses.

This last bound propagates with $m$ replaced by $m+2d$. Indeed the [exact zero update](../../../../lean/WittCarryAtlas/Ternary/ZeroTail.lean) subtracts $((\widetilde A+\widetilde B)^{3^j}-\widetilde A^{3^j})/3^j$ from $R_{j+1}$. Its order is at least $(3^j-1)d+m$ for $j\ge2$, enough since $3^j-1\ge2j+1$. For $j=1$ the sole contributing term below $m+2d+h$ is $\widetilde A^2\widetilde B$, subtracted. The first response still agrees with its old leading monomial in that window relative to $d$. This proves the asserted gap propagation. Together with Section 1 this concludes the claim.

## 6. What the ABC comparison does and does not show

The translated Witt vector $X=(1,w,0,\ldots)+[t]=1+(t,w,0,\ldots)$ evaluates
$$
G_n(X)=(X_{n+1}-X_n)^b-\lambda X_n^a
$$
to our binomial. The equality follows by splitting off the disjoint positive-coordinate tail. This is a concrete local test of polynomial cancellation after translation. The two monomials tie on the chosen arc and the normalized units determine the remaining contact. There is also a general local observation. If a polynomial in $A,B$ has a unique monomial of minimum weight $di+ej$, its order is that weight. For a tie the homogeneous part for these weights must vanish at $(\alpha,\beta)$ before the order can increase. With coprime $a,b$ and $e/d=a/b$, the tied exponents differ by multiples of $(a,-b)$. Factoring a monomial leaves a univariate polynomial in $B^b/A^a$. A root of multiplicity $k$ at $\lambda$ raises that part's order by exactly $kJ$. Higher weight parts can intervene or tie. This gives a direct application of the binomial calculation beyond two terms.

In the [ABC application](https://github.com/lsernau/abc-lean/blob/main/src/New/Vojta/Abc/SlopeOne.lean) the auxiliary polynomial must satisfy simultaneous pole bounds in the required charts. The [Witt vanishing theorem](https://github.com/lsernau/abc-lean/blob/main/src/New/WittVanishing/Main.lean) obtains chains at arbitrarily large primes under global height and multiplier hypotheses. Under the degree and `ClearsPoles` conditions it forces vanishing after a specified specialization $\pi$ for bounded stages. Its multiplier is separate from our field sign $\lambda$.

Our prime is fixed at 3. The two-variable polynomial is fixed but the coordinate index $n$ increases. A single selected arc gives no uniform chart bound. Even the specialization at $t=0$ alone is automatic here because $A(0)=B(0)=0$. The extra content is how long the zero coefficients persist. A direct test for a proposed uniform estimate would need a fixed jet level, a specified class of charts and control at every required valuation. No implication for the ABC height inequality follows from these families.

## 7. Reproduction and scope

From the worktree root, with Python 3.10+, C++17 and GMP (adjust the Homebrew paths on other systems), run

```sh
c++ -O3 -std=c++17 exploration/fast_suffix.cpp -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib -lgmp -o /tmp/witt-binomial-ghost
python3 -B research/arithmetic/astra/binomial/check.py /tmp/witt-binomial-ghost
```

The [test script](check.py) uses actual integer ghosts and compares normalized polynomial coefficients. [Recorded output](checks.txt) includes inclusive cutoffs. It covers all 1,093 words through length six, including the empty identity. For nonempty words the primitive and doubled excesses are measured through relative degree 32, the tripled one through 96. For the 316 unit-ending stems in the strict interval it checks all four sign choices on the entire relative window below $L$, including the exact excess whenever $9J<L$. The input cap for `10220011` and `10220022` in the short comparison is 100. The 108 endpoint, finishing and tail cases use the order and gap cutoffs in `families()`. The last three examples use the predicted excess as relative cutoff. The computations do not establish the infinite-family statements.
