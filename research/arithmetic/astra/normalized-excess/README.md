# How large is the excess relative to the first order?

Research arguments pending independent review. Base `4e81fa06a83ca93407fb3e4b5e244aad2643095a`. Uses the [signed binomial note](../binomial/README.md), including its research claims D8 and D9, and the linked Atlas carry estimates. These extensions are separate from the Lean milestones.

For a nonempty word let $A=\alpha t^d U$, $B=\beta t^e V$ over $\mathbb F_3$, $U(0)=V(0)=1$. Fix $r=e/d=a/b$ in lowest terms. Take $\lambda=\beta^b/\alpha^a$ and write
$$
J=o(B^b-\lambda A^a)-ad=o(V^b-U^a),\qquad \rho=J/d.
$$
The opposite sign gives zero excess. We keep the exponents primitive throughout. Multiplying both by a power of three would inflate the answer by Frobenius.

**Is $\rho$ unbounded for a fixed slope?** Still open here. The following results separate three parts of the question.

* For any **fixed finite pair** $(d,e)$, even with unlimited word length, the signed spectrum $(\alpha,\beta,J)$ is finite and effectively computable. Section 1 proves termination.
* For **every fixed rational slope** $r\ge1$ and either prescribed sign there is a constant $c_r>0$ and a sequence with $d\to\infty$ and $J\ge c_r d$. Section 2 constructs these families. Section 3 gives an exact constant at $8/7$ and infinitely many other positive values at that same slope.
* On a **safe, uninterrupted unit run** in $3/2<r<2$, large values at a given slope are isolated. Section 4 extends the [17/9 argument](../../../../exploration/ratio-seventeen.md) to both orientations, with an explicit threshold. It does not bound the size of the first large value or cover fresh entrances after zeros.

Thus at a fixed slope any sequence with $\rho\to\infty$ must have $d\to\infty$. Simply iterating unit pairs from one safe input in the open band cannot supply such a sequence.

## 1. Why fixing the pair gives a terminating computation

### A long zero gap gives a diagonal Witt tail

At each inclusive precision $K$ there is a length independent of the prefix after which padding with zeros gives the same response at every subsequent coordinate modulo $t^{K+1}$. Here is a direct proof with the [finite difference rows](../../../../exploration/finite-coverage.md#exact-finite-rows). Work additively modulo $3\mathbb Z_{(3)}$ on normalized ghosts, with the indicated canonical lifts. Let $L$ be the first index with $H_{\rm run}(L)>K$. Rows $j\ge L$ vanish at this precision by the [run law](../../../../lean/WittCarryAtlas/Ternary/RunLaw.lean).

Number successive zero extensions by $s$, starting at zero. Write $u_s$ for the coefficient lift of the current first response, and $F_j(u)=u^{3^j}/3^j$. The zero update is
$$
a_{j,s+1}\equiv a_{j+1,s}+F_j(u_s)-F_{j+1}(u_s).
$$
Suppose all coefficients below degree $k$ of $u_s$ are fixed for $s\ge s_0$. This holds initially at $k=1$. All $F_j$ with $j\ge1$ then have fixed coefficients through $k$ since the arguments have zero constant. Unrolling row 1 after $L$ more zeros telescopes to $F_1$ through $k$ since $F_L$ vanishes there ($3^L>K$). Hence row zero gives $u_{s+1}=u_s$ through $k$ for $s\ge s_0+L$. Thus $KL$ zeros suffice. This proof allows the stabilized value to depend on the prefix.

### A diagonal tail cannot give an identity after a nonempty suffix

Let $v$ have length $\ell\ge1$ and first digit $c=\pm1$. Over $\mathbb F_3[x]$ set
$$
z=(x,x,\ldots)+(v_0,\ldots,v_{\ell-1},0,0,\ldots),\qquad
P=z_\ell,\qquad Q=z_{\ell+1}-z_\ell
$$
using Witt addition. Both vanish at $x=0$. For $j\ge1$ the top term of $z_j$ is $-c x^{3^j-1}$. For $j\ge2$ the next coefficient at $3^j-2$ is $-1$. Indeed in the integral ghost recursion the cross terms of $x^{3^j}-(x+c)^{3^j}$ give these coefficients after division by $3^j$. The second one is $-c^2(3^j-1)/2$ before reduction. Earlier positive-index powers have degree at most $3^j-3$ by induction, and the remaining diagonal inputs have degree at most $3^{j-1}$. At $j=1$ these lower terms do not affect the top coefficient.

Put $D=(3^\ell-1)/2$, $E=3D+1$. An identity $Q^b=\lambda P^a$ forces $(a,b)=(E,D)$ by degree. Unique factorization would give $P,Q$ equal to scalar multiples of $R^D,R^E$ for one quadratic $R$ over $\mathbb F_3$ vanishing at zero. A double zero is impossible by the second coefficient of $Q$. The other root would be a nonzero field element $x_0$ with $z_\ell=z_{\ell+1}=0$. Evaluate in balanced ternary, where the incoming carry is $0,1$ or $-1$. At position $\ell$ the sum is $x_0$ plus that carry. A zero trit forces an actual sum of zero, so the outgoing carry is zero. The next trit is $x_0$, a contradiction.

### Compactness and the algorithm

If $J$ were unbounded at the fixed pair, take a sequence with $J\to\infty$ and constant signs. The [run bound](../../../../ternary/orders/run-law.md) gives $3^{s/2}\le d$ for $s$ unit digits. Pass to a subsequence with the same list of unit digits and each intervening, initial and terminal zero count either fixed or tending to infinity. If all are fixed, [D9](../binomial/README.md#exact-identity-is-exceptional) rules out an identity for this nonempty word.

Otherwise choose the **last** growing gap. The suffix $v$ after it is fixed. At its start the padded prefix has a Witt tail converging along a further subsequence to $(X,X,\ldots)$ for some $X\in t\mathbb F_3[[t]]$. Indeed the finite-precision stabilization just proved gives equality at every fixed precision eventually, and one can successively select constant coefficients over the finite field. An empty suffix would give limiting $B=0$, impossible since $e$ and $\beta$ are fixed. Otherwise $v$ begins with a unit. Splitting off its shifted Witt vector by additivity of Verschiebung gives limiting responses $P(X),Q(X)$ by polynomial continuity. Since $d$ is fixed, $P(X)\ne0$, hence $X\ne0$. Substitution of such an $X$ is injective on $\mathbb F_3[x]$ by its positive order. But $J\to\infty$ forces the diagonal identity just excluded.

For the computation take $K=\max(d,e)+h$, starting with $h=1$. Traverse the entire reachable finite row graph at $K$ with a nonempty flag. At each target vertex read $A$ and $B=A(w0)-A(w)$, then compare normalized powers through relative degree $h$. If any comparison is unresolved increase $h$ and repeat. The bound just proved guarantees termination. Each resulting class is a regular language. The empty word, if requested, adds the known identity at $(1,4)$ separately.

## 2. Positive normalized excess at every slope

Call a family linearly separated if both normalized units are $1+O(\eta d)$ for some fixed $\eta>0$ as $d\to\infty$. Here $O(N)$ denotes order at least $N$. Then $J\ge\eta d$ for the matching sign. In this section $f\sim g$ means agreement up to an error of order at least $o(g)+\epsilon d$ for some fixed $\epsilon>0$. Each use is at a fixed slope. Products, fixed positive powers and noncancelling sums with linearly separated competing terms preserve the required precision. A fixed positive scale factor on the orders only changes the constant.

Use safe unit-ending words as in [the seed and carry estimates](../binomial/README.md#2-carry-estimates-used-below). Write $S_i(w)=w0ii$. For $1<r<2$ the [two estimates](../binomial/README.md#3-two-repetitions-preserve-the-slope-and-magnify-the-excess) give
$$
(A_{S_i},B_{S_i})\sim (B^3,-iA^6).
$$
Thus one such block takes linearly separated families to linearly separated families at $2/r$. Two blocks restore the ratio and allow both leading signs to be assigned independently. We only use a **fixed** number of these blocks when transferring a family.

**Open band $3/2<r<2$.** Start with the safe D1 seed for this ratio. Append arbitrary pairs of units. The [unit update](../../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean) and [row zero](../../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean) give
$$
A'=B-iA^2,\qquad B'=A^3+iA^4+O(9d/2).
$$
The intermediate ratio $3/r$ is still in the band. After two digits the orders triple and both signs persist. More precisely
$$
A''=A^3+O(2e),\quad B''=B^3+O(6d).
$$
Thus a common gap $h$ increases to at least $\min(3h,2e-3d,6d-3e)$. Starting from $h=1$, its ratio to the first order stays at least $\min(1/d_{\rm seed},(2r-3)/3,2-r)>0$. Applying $S_i$ also covers $1<r<4/3$.

**Boundary ratios.** For $2$ the [declining tie construction](../binomial/README.md#4-both-signs-at-the-endpoints-and-up-to-three) starts at `1` and appends $-\beta,1$ at each step. It has $d_n=2\cdot3^n$ and gap at least $d_n/3$ for $n\ge1$. Its first intermediate step alone gives $3/2$ with linear gaps, since $B+\beta A^2$ has coefficient $2\beta\ne0$ at $2d$ and the other response is $A^3+O(4d)$. One $S_i$ gives $4/3$.

**Middle interval $4/3<r<3/2$.** We check that the D1 block $F_1$ transfers linear gaps from every $4/3<s<2$ to $8/9+s/3$. This precision check matters because the block has a genuine cancellation. Iterating the inverse map $r\mapsto 3r-8/3$ triples the distance above $4/3$. Stop at the first value at least $3/2$, which is below $11/6$. The previous cases supply the starting family.

Use $m=d,n=e=sm$, $I(w)=w01$, $S=S_1$, $Y(w)=S(w)0$. From the carry estimates $A(I(w))\sim -A^2$ and $A(Y(w))\sim B^3$, since $3n<6m$. Put $\ell=8m+3n$. Choose an integer $p$ just above $4m+3n$ by a small positive multiple of $m$ such that $p<10m$ and $p+4m\le9n$. This is possible since $4m<3n<6m$. The safe [row-2 window](../../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean) includes $p-1$ since $p<\min(27m/2,9n)$. Also $p<3(2m+n)$. Thus [fourth_cube and Range.drift](../../../../lean/WittCarryAtlas/Ratios/Drift.lean) give `Drift w p`. The range holds by the strict inequalities on $s$. Since $8m<p<10m$ and $d(S(w))=3n$, [Drift.transport](../../../../lean/WittCarryAtlas/Ratios/Repetition.lean) gives
$$
A(Y(I(w)))=A(I(w))^4(1-A(I(w)))A(Y(w))+O(p+4m)\sim A^8B^3.
$$

Write $u=I(w)$, $v=S(u)$, $z=v0$, $l=z1$. By `Drift.stable`, $u$ is stable, with orders $(2m,4m)$. Now $12m<d(z)=\ell<14m$, so [Wing.pair and Wing.left](../../../../lean/WittCarryAtlas/Ratios/Fork.lean) give orders $(12m,12m)$ at $v$ and $(2\ell,36m)$ at $l$. Safety is retained since the zero after $v$ gives $\ell<18m$ and the earlier zeros follow strict pairs. The section 2 estimates of the binomial note give $B(v)\sim -A(u)^6$. The proof of `Wing.left` gives $e(z)\ge32m$, so $A(l)\sim -A(z)^2$. The [shift to C](../../../../exploration/scale-nine.md#1-two-reusable-coefficient-comparisons) gives $C(z)=B(v)^3+O(54m)$ using $Q(v)=12m$, $d(z)>12m$, $e(z)\ge32m$. Thus $B(l)\sim B(v)^3$ by the unit formula. Finally $F_1(w)=S(l)$, with orders $(108m,12\ell)$ and the claimed ratio. All margins are linear at fixed $s$.

**Remaining slopes.** For clarity, the extensions in [sections 4 and 5](../binomial/README.md#4-both-signs-at-the-endpoints-and-up-to-three) preserve this stronger assertion as follows.

| Target | Transfer of linear gaps |
|---|---|
| $2<r<3$ | From $2r/3$, apply $S_i$ then one unit. The margins $6e-6d$ and $\min(27e/2,18d,12e)-9e$ are positive multiples of $d$. |
| $1$ | Apply $S_\beta$ to ratio two, or $S_i$ to $9/4$. At $6d$ the first coefficient is respectively $\beta$ or $-i$, and the second is $-i$ with $i=\beta$ in the first case. At equality $K=-AB(A+B)+O(9d/2)$ has margin $d/2$ above $4d$. For $9/4$ both $K$ and $C(w0)$ clear their thresholds by linear margins. |
| $3$ | For the positive sign append zero at ratio two. For the negative sign use the positive trigger at ratio two, append `011` and one unit. The divided-cube estimate there is $C(S)=A(S)^3+O(20d)$ at order $18d$, leaving margin $2d$. |
| $3<r<5$ and higher | Use two zeros from $r/3$ for the base interval. At 5 use ratio two or $5/3$ with opposite signs. In $B^3-A^5$ the leading coefficient survives and the quoted remainder has linear margin. Further zeros add 2 to the ratio and preserve any sufficiently small gap $h\le\min(d,e-d)$ measured at the original input. |

These transfers give either prescribed $\lambda$ by the sign choices in the binomial note. Taking the smaller constant for the two choices gives $c_r$. The argument supplies no absolute constant independent of $r$.

## 3. A constant and a decreasing sequence on the same ray

Let $w=$ `10220011`, with $(d,e)=(63,72)$ and $J=1$. Put $T=S_1\circ S_1$. For $m,n\ge0$ start at $T^m(w)$, apply $S_1$, append **any** $2n$ units, then apply $S_c$. The result has
$$
(d',e')=18^{m+1}3^n(63,72),\qquad J'=9^{m+1}3^n,\qquad
\boxed{\rho'=\frac1{126\cdot2^m}}.
$$
Its signs are $(-1,-c)$, so the coefficient in $B^7-\lambda A^8$ is $\lambda=-c$.

Indeed D8 gives $J_m=9^m$ at scale $18^m$. After the first $S_1$ the slope is $7/4$ and the normalized comparison is $U^{24}-V^{21}$ to relative precision at least $27\cdot18^m>3J_m$. Its order is $3J_m$. Each unit pair now triples the excess exactly since $3J<d/2$ at this stage and that strict inequality persists. Finally $S_c$ compares $U^{42}$ with $V^{24}$ in the current units. The difference has order $3J$ by the sixth power law and the errors start at least $d/2$ above the leading terms. This proves the formulas. Varying $m$ at fixed $n$ gives decay, while varying $n$ at fixed $m$ gives constant normalized excess.

### A separate upper bound for a double-zero entrance

Suppose a safe unit-ending word $u$ has orders $(4s,8s)$, a unit $i$ gives $v=ui$ of first order $13s$, and $w=v00cc$ with $c$ a unit. This includes `10220011` with $u=$ `102`. Then
$
(d(w),e(w))=(63s,72s),\qquad 3\nmid s\ \Longrightarrow\ J(w)\le s.
$
Thus this entrance has $\rho\le1/63$ at every such scale, with equality at $s=1$. No assertion of exhaustiveness is needed.

Indeed $B(v)=A(u)^3+O(16s)$ by the unit formula, so $m=d(v0)=12s$. The first zero is safe because $d(v)\ne e(v)$. Put $Z=v00$, $x=A(Z)$, $j=B(Z)$. The [two-zero calculation](../../../../exploration/scale-nine.md#2-two-zeros-with-the-preceding-depth-visible) gives $e(v0)>2m$, $C(Z)=O(6m)$ and
$
j-x^3=-A(v)^3+O(4m).
$
For the last precision, the shift to $C(v0)$ holds all the way below $4m$ here since $Q(v)=m$ and $d(v)=13s>m$. Thus $o(j)=3m$. The repeated-sign window gives $A(w)=x^2A(v)^3+O(6m)$. Also $A(Zc)=j-cx^2$ and $Zc$ has orders $(2m,4m)$ by the unit formula and $C(Z)=O(6m)$. Hence $B(w)=-cx^6+O(8m)$.

Write $N(f)$ for removal of the leading monomial including its coefficient. Through relative degree $s$, the normalized comparison after division by the common unit $N(x)^{16}$ is
$
N(x)^{26}-N(A(v))^{24}.
$
But $x=A(u)^3+A(v)+O(16s)$, so through relative degree $s$ its normalization is a cube plus a nonzero term at $s$. If $3\nmid s$, the coefficient at $s$ of the displayed comparison is nonzero since $26$ is a unit and the second power is a cube. When $3\mid s$ the same argument allows a collision at $s$.

## 4. Isolation at every reduced slope in the open band

**Claim.** Suppose a safe unit-ending word has $3/2<r<2$. Set
$$
D(r)=
\begin{cases}
(r-1)/2 & 3\nmid a,\\
(3-r)/2 & 3\mid a.
\end{cases}
$$
If $\rho\ge D(r)$, every extension by a positive even number of units has $\rho'<D(r)$. This includes both signs of each response. For $17/9$ it recovers $4/9$. The words `11011` and `110111` attain their respective thresholds $1/3$ at $5/3$ and $3/5$ at $9/5$, so the even-step restriction matters.

### One pair and its first correction

Use $X=A$, $Y=B$ initially. Appending signs $i,c$ gives, by applying the single-unit formulas of section 2 twice,
$$
\begin{aligned}
X' &= X^3-cY^2-icYX^2+(i-c)X^4+O(9d/2),\\
Y' &= Y^3-iX^6+O(4e).
\end{aligned}
$$
The new depths are $3d,3e$ with the old signs. Let $p(k)=3^{v_3(k)}$. Then
$$
J'\ge \min(3J,F),\qquad
F=\min\{p(a)(2e-3d),\,3p(b)(2d-e)\}.
$$
Equality holds if $3J\ne F$. Indeed the two corrections to the cubes start with nonzero terms at relative orders $2e-3d$ and $6d-3e$, respectively. Powering multiplies these orders by $p(a),p(b)$. They cannot tie each other. After dividing by $\gcd(d,e)$, if $3\nmid a$ the first is prime to three and the second divisible by three. Otherwise the first is divisible by nine and the second exactly by three. A tie with $3J$ is possible. The rest of the proof controls arbitrarily many such steps without assuming strictness.

### Use the orientation with numerator prime to three

The two alternating ratios can always be written as $a/b$ and $3b/a$ with $3\nmid a$ and $\gcd(a,b)=1$. From now on these letters denote that orientation even if the input starts at $3b/a$. Use weights in units of the current scale $k$, so the first orientation has orders $b,a$ and the other has $a,3b$. Put
$$
H=(a-b)/2,\quad \delta=2a-3b,\quad q=2b-a>0.
$$
The high-excess tests are $J\ge kH$ and $J\ge 3kH$, respectively. Note $\delta=2H-q>0$, $2H<b$ and $3H<a$.

Model the first orientation using the two pair polynomials displayed above with remainders omitted. Allow relative errors of at least $H$ in $X$ and $H+q$ in $Y$, multiplying the scale $k$ by three after each pair. These allowances propagate. In the first line the lower bounds for the error relative to $3b$ in old weights are
$$
3H,\quad \delta+H+q,\quad a-b+H,\quad b+H,\quad 3b/2 .
$$
All are at least $3H$. In the second line the corresponding bounds are $3(H+q),3q+3H,a$ relative to $3a$, all at least $3(H+q)$ since $a>3b/2$. Consequently the normalized discrepancy is correct below $H$ at every modeled pair. For a further **single** sign $i$, use the model
$$
P=Y-iX^2,\qquad Q=X^3+iX^4.
$$
The errors in $P,Q$ have relative weights at least $H+q,3H$. Indeed $q+H$ suffices for the square correction and $b+H,3b/2>3H$ for the second response. In $Q^a-\lambda P^{3b}$ these give relative precision at least $3H$ by Frobenius.

Here are the two initializations. We use true series only to choose a parameter. A unit with constant 1 has a unique $a$-th root with constant 1 by successive coefficient comparison since $3\nmid a$.

1. Starting high at $a/b$, choose $T$ of order $k$ with $Y=\beta T^a$ and leading coefficient 1 for $T$. The high test gives $X=\alpha T^b$ to relative weight $H$, since the normalized $a$-th power detects the first difference. Start with these two monomials in the variable $S=T$.
2. Starting high at $3b/a$, let the input be $X_0=\alpha T_0^a$, $Y_0=\beta T_0^{3b}$ to relative weight $3H$, taking $X_0$ exact. Append the **first** unit $i$. The new second response is $\alpha T_0^{3a}$ to relative weight $a$. Write it exactly as $\alpha T^a$ with $T/T_0^3=1+O(ak)$. In the extension allowing cube roots put $S=T^{1/3}$. Start the first orientation at scale $3k$ with model
$$
X=\beta S^{3b}-i S^{2a},\qquad Y=\alpha S^{3a}.
$$
Indeed $Y_0-iX_0^2$ agrees with that $X$ to relative weight $3H$ in old units. Replacing $T_0$ by $S$ costs at worst relative weight $a>3H$. The model first order is $3bk$ and its first exponent outside $3\mathbb Z$ occurs at relative weight $\delta/3<H$ in new units.

### Tracking an exponent that survives

All model calculations are now polynomials in the **fixed** variable $S$. In case 1 take the first pair. Its first response has a term $-cY^2$ of relative weight $\delta/3$ in new units with exponent $2a$ prime to three. Earlier terms are cubes and the terms of weights $a-b,b$ in old units are later. The second response is a cube. In case 2 we already have this situation before the first modeled pair.

At each such stage the leading exponent of $X$ is divisible by three, $Y$ is a cube and the first exponent outside $3\mathbb Z$ in $X$ has relative weight $v<H$. In the next first response the product $-icYX^2$ propagates this term with nonzero coefficient since $2\ne0$. The two earlier summands are cubes and the fourth power contributes outside $3\mathbb Z$ no earlier than $b+v$. Thus
$$
v_{\rm next}=(a-b+v)/3,\qquad H-v_{\rm next}=(H-v)/3.
$$
The term also survives in $X^a$ since $3\nmid a$, while $Y^b$ is a cube. This proves isolation in case 1, with relative excess in scale units at most $v$.

For case 2 we need the **next single step** after each modeled stage. Track exponents outside $9\mathbb Z$ in $Q^a-\lambda P^{3b}$. In $P=Y-iX^2$ no exponent outside $3\mathbb Z$ occurs before relative weight $q+v$. Hence $P^{3b}$ has only multiples of nine through relative weight $3v$. In $Q$, the cube $X^3$ has its first exponent outside $9\mathbb Z$ at relative weight $3v$. The term $iX^4$ cannot interfere there, for the following reasons.

* At initialization $3v=\delta<b$, so the fourth power starts later.
* At each later stage let $v_-$ be the previous tracked weight. The first exponents outside $9\mathbb Z$ in $X,Y$ have relative weights **at least** $v_-,q+v_-$, respectively. For the first pair out of initialization, $X^3$ gives the bound $v_-=\delta/3$, the other first-line summands start at or above $\delta/3$ in new units, and $Y^3-iX^6$ gives the second bound since $Y$ is a cube. For the induction step, the current $X^3$ gives the bound $v$ in new units. In old units the other three summands have only multiples of nine below $\delta+q+v_-,a-b+v_-,b+v_-$ respectively. All are at least $3v=a-b+v_-$. The second line again gives $q+v$ in new units.
* It follows that $3v-b=v_--q<v_-$, so $X^4$ contributes only multiples of nine through the required cutoff. The crude estimate using just the start of the previous square term would require $3H-b\le\delta/3$, which fails for $a/b>9/5$. Tracking both coordinates is essential for this argument.

The leading exponent of $Q$ is a multiple of nine. Its first term outside $9\mathbb Z$ therefore survives in $Q^a$. This detects a discrepancy at or below relative weight $3v<3H$ within the proven precision, regardless of sign. The first unit used to initialize case 2, any number of modeled pairs, and this last unit give exactly all positive even returns. This finishes the claim.

## 5. Evidence and reproduction

From the worktree root, with Python, a C++17 compiler and GMP, run the following. Adjust the Homebrew include and library directories if needed. The exhaustive computations can take several minutes and about a gigabyte of memory.

```sh
c++ -O3 -std=c++17 exploration/fast_suffix.cpp -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib -lgmp -o /tmp/witt-binomial-ghost
python3 -B research/arithmetic/astra/normalized-excess/check.py /tmp/witt-binomial-ghost
python3 -B research/arithmetic/astra/normalized-excess/models.py
```

[Recorded results](checks.txt) combine the following checks, run in parts with assertions enabled.

* [Direct ghosts](check.py) via the [binomial utilities](../binomial/check.py) on every unit-ending word of length 1 through 7 at inclusive degree 256. For each of the 144 open-band inputs, all 4, 16 and 64 possible extensions by one, two and three pairs were computed through inclusive degree $3^n(e+d)$. The test measures excess up to the relative threshold rounded down plus one, capped by $3^nd$. It checks the orders and signs, the strict or tied one-pair rule and the isolation conclusion for every high input. It does not infer safety from a successful numerical test.
* The same driver checks eight $8/7$ examples through $e'+J'$ including both signs, with middle pairs `12`. The largest inclusive cutoff is 23,409.
* For the three fixed pairs the search prunes the [archived order graph](../../../../ternary/pairs/README.md) by reverse reachability and traverses its product with the [full rows](../../../../exploration/coverage08.py) at $K=e+6$. This part **relies on the archived graph for coverage**. At every visited product state it compares clipped orders. It reads coefficients independently of the graph labels, deduplicates by full state and records a shortest word for each triple. The representatives were also checked using direct ghosts. This is a finite graph computation over all word lengths, with no safety filter.
* [Polynomial checks](models.py) start from positive monomial inputs for each orientation with denominator $b\le24$ in the orientation prime to three. For all sign choices at initialization and two further pairs, they check the predicted first exponents outside multiples of three or nine. These are tests of the model polynomials, separate from word data.

### The first three multiples of the minimal $8/7$ pair

| $(d,e)$ | $(\alpha,\beta)$ | Only matching $J$ | $\rho$ |
|---|---|---|---|
| $(63,72)$ | $(-1,\pm1)$ | 1 | $1/63$ |
| $(126,144)$ | $(\pm1,\pm1)$ independently | 2 | $1/63$ |
| $(189,216)$ | $(-1,\pm1)$ | 3 | $1/63$ |

The [minimum](../../../../exploration/scale-nine.md) is already verified in Lean. The spectra here are computational. The guess that $\rho$ must always be $1/63$ on this ray fails at $(1134,1296)$ in section 3.

### What to test next

A useful next target is the **first high occurrence** on each safe band run. Trace back through the final zero, keeping the signed coefficient at the one-pair tie $3J=F$. An unrestricted bound would also have to handle new entrances, other bands and any exceptional words. The local contact estimates here still let the Witt coordinate index vary. They provide no uniform pole bound or simultaneous vanishing across the charts of the [ABC comparison](../binomial/README.md#6-what-the-abc-comparison-does-and-does-not-show).
