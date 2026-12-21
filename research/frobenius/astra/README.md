# Frobenius excess at the reflection point

Astra research note, based on Atlas commit `8b11f5d`. This is a mathematical argument with a small reproducible integer calculation. Independent review is pending. There is no Lean formalization here.

**Result.** For the genuine normalized word $w_k=1^{2k}2$, set $s=t-1$, $q=3^k$ and $R=B-A^3$. Write $o$ for order in $s$. For every $j\ge0$ and $k=3j+2$,

$$
R(1+s)=s^{9q+3^{j+2}}+\text{higher terms}.
$$

The same argument gives shifted laws for $1^{2k+1}2$ and $1^{2k}00$. The direct computation for $k=11$ reached degree 1,771,470 and gave $M=1,594,566$, sign $+1$. The [experiment log](experiments.md) distinguishes the direct tests from the much larger cases using polynomial recurrences.

## 1. Review of the three-point argument

I use the conventions of [Three points](../../../geometry/three-points.md). In particular $B=A_{w0}-A_w$ and $2=-1$. The following checks recover the earlier claims.

* For odd $p$, the symmetric sum $[1]+[t]+[-1-t]$ has zero initial coordinate. The input tail also has zero initial coordinate. Adding $[1+t]$ to their sum replaces just that coordinate, by the decomposition $[a]+V(u)=(a,u_0,u_1,\ldots)$. This proves reflection for every positive coordinate and hence for $A,B$. Negation of a Teichmüller representative here uses odd $p$.
* In characteristic three, invariance means evenness in $s$, so the polynomial factors uniquely through $z=s^2$. At $0,-1$, $z-1=t(t+1)$ has simple zeros. At $1$ every quotient order doubles. At $t=1$ the balanced carry continues exactly through the initial ones and stops at either other digit. Thus $A(1)$ is the indicator of the all-ones word and $B(1)=-A(1)$.
* At zero the [signed run law](../../../ternary/orders/run-law.md) gives $o_0(A)=2q$, sign $-1$ except for $k=0$ where it gives $+1$. For $k\ge1$ the even positions of $w_k1$ sum to $k+1$ and its first digit is 1. Thus $A_{w_k1}$ starts no earlier than $4q$ with coefficient $-k$ there. Adding $A^2$ gives $1-k$ for $B$. For $21$ the first digit changes, giving $-1$ for $B_2$ at 4. Reflection multiplies a leading sign by $(-1)^{\text{order}}$, which matters for odd second orders.
* The fixed-point calculation below gives $o(A)=2q$, $o(B)=6q$, both signs negative. This proves the three multiplicities and the stronger congruence $A\equiv -(t^3-t)^{2q}$ modulo $(t^3-t)^{2q+1}$ for $k\ge1$ by coprimality. The derivative of $t^3-t$ is $-1$ at each point. The $4q$ coefficient of $B$ at the origin cancels for $k\equiv1$ and the $8q$ coefficient of $R$ at the fixed point cancels for $k\equiv2$ modulo three.

## 2. Two coordinates with sharp precision

Let $f_i=A_{1^{i-1}}(1+s)-1$. The all-ones input has output $-1+s$ in position zero and $-1+f_i$ at positive indices, since the terminal one adds one to the readout. Only a finite prefix is used. Put

$$
x_k=f_{2k+1},\quad y_k=f_{2k+2},\quad x=x_k,\ y=y_k,\quad x'=x_{k+1},\ y'=y_{k+1}.
$$

Here and below primes denote steps. The two comparisons we will need are

$$
\begin{aligned}
x'&=x^3-x^4+y^2+x^5+\mathbf1_{k=0}s^{10q}
     &&\text{through }10q,\\
y'&=y^3+(x')^2-y^4 &&\text{strictly below }18q.
\end{aligned} \tag{1}
$$

### Ghost justification

For $b=\pm1$ use $F_r(b,Z)=((b+Z)^{3^r}-b^{3^r})/3^r$ and $D_r=F_{r+1}-F_r$. Subtract constant ghosts, divide the index-$n$ ghost by $3^n$, then subtract the analogous index-$(n-1)$ identity. This gives

$$
\tilde f_n\equiv D_{n-1}(1,s)-D_{n-1}(-1,s)
-\sum_{i=1}^{n-1}D_{n-i-1}(-1,\tilde f_i).
$$

Tildes denote coefficientwise balanced lifts. Congruence here means additive agreement modulo $3\mathbb Z_{(3)}$ in each coefficient. A lift change divisible by three changes a $3^r$ power by a multiple of $3^{r+1}$ by successive cubing. This permits the lifts even when the original constant terms lift differently. All later products and cube roots of *reduced* expressions take place in characteristic three. In particular we never cube a rational congruence.

Define $H(2i+1)=2\cdot3^i$, $H(2i+2)=4\cdot3^i$. By the [scalar bounds](../../../exploration/scalar-bounds.md), the direct term first contributes $-1$ at $H(n)$ for odd $n$, $+1$ for even $n$. The split at $i$ costs at least $H(i)H(n-i)\ge H(n)$ by induction. Equality occurs exactly for two odd indices, giving $+1$ per split. Therefore

$$
x=-s^{2q}+\cdots,\qquad y=(k+2)s^{4q}+\cdots
$$

where a displayed zero allows later onset. In particular no lower terms in the balanced lifts can expose higher scalar powers.

### Two extra scalar windows

For $Q=3^m$, the even-index **difference** $D_{2m}(1,s)-D_{2m}(-1,s)$ consists through $10Q/3$ of $-s^{2Q}$ and, if $m\ge1$, $+s^{10Q/3}$. The odd-index difference through degrees strictly below $6Q$ is just $s^{4Q}$.

Indeed the known odd powers $3Q$ and $5Q$ cancel between signs, including the exceptional zero at index 2 and the divided cube at index 0. To check the remaining gaps, use the scalar product formula with $N=3^r$,
$$
[Z^d]D_r=\frac{(-b)^{d-1}}d
\left(\prod_{i<d}(1-3N/i)-\prod_{i<d}(1-N/i)\right)
$$
with positive $i$. For $r=2m$, $m\ge1$, and $3Q<d\le10Q/3$, the product difference is divisible by $Q/3$. Only $d=10Q/3$ is a multiple of $Q/3$ there. Modulo $Q$ only $i=3Q$ matters and the difference is $-2Q/3$. Division gives coefficient $-b$ in the residue field. For $r=2m+1$, $5Q<d<6Q$, every $N/i$ is divisible by $Q$ and no $d$ is. For $m=0$ these open gaps are empty. This proves the two windows.

### Reindex the splits

Keeping the first two scalar terms when needed gives, through $10q/3$ for $x_k$ and strictly below $6q$ for $y_k$,

$$
\begin{aligned}
x_k &= -s^{2q}+\mathbf1_{k\ge1}s^{10q/3}
+\sum_{i<k}(-x_i^4+x_i^5+y_i^2)^{3^{k-1-i}},\\
y_k &= s^{4q}+\sum_{i\le k}(x_i^2)^{3^{k-i}}
-\sum_{i<k}(y_i^4)^{3^{k-1-i}} .
\end{aligned} \tag{2}
$$

All sums start at zero and the fractional monomial is omitted at $k=0$. For the first line an $x_i$ split uses the odd scalar row with $Q=3^{k-1-i}$ through $5Q$, and a $y_i$ split uses the even row through $5Q/2$. In the second line an $x_i$ split uses the even row strictly below $3\cdot3^{k-i}$ and a $y_i$ split uses the odd row strictly below $9Q/2$. Thus no divided cube on a substituted input is needed. The formulas are field identities at these precisions. Cubing them triples the cutoffs. Comparing to the next step leaves exactly (1), including the initial extra monomial.

## 3. The residual is controlled by one smaller difference

For any number of ones followed by 2, let $a,b,c$ be the three successive $f_i$ starting at index one more than the number of ones. The unit update and sibling difference in [the Atlas](../../../geometry/three-points.md#change-the-last-digit) give

$$
A=a-a^2+b,\qquad
B=c-a^8+a^7+a^5-a^4b-a^4-a^3b+a^2b^2-a^2b-ab^2-b^2.
$$

For example these follow by substituting $A_w=1+a$, $B_w=1+b+(1+a)^2$ and $B_{w1}=1+c+(1+b)^2$ into $B_{w1}-B_{w2}=A_w^8-A_w^4-A_w^2B_w^2$, with $w$ the ones prefix. For $w_k$ use $(a,b,c)=(x,y,x')$. This gives the fixed-point orders in §1. Inserting (1) gives

$$
R=-x^2(y-x^2)+2x^5-x^3y-xy^2+\mathbf1_{k=0}s^{10q}
\quad\text{through }10q. \tag{3}
$$

In particular the signed boundary is $-(k+1)$ at $8q$, with nothing earlier. When $k\equiv2\pmod3$, $y$ has leading coefficient 1 and the three degree-$10q$ corrections sum to $-2+1+1=0$. Hence in this class the first product alone works **through** $10q$.

## 4. Why three steps multiply the excess by three

Work in $\bigcup_{m\ge0}\mathbb F_3[s^{1/3^m}]$, with order given by the least exponent. A $q$-th root simply divides exponents by $q$. Use

$$
X=x^{1/q}/s^2,\qquad Y=y^{1/q}/s^4,\qquad U=X^2,\qquad V=Y-U.
$$

In these coordinates the next step uses $3q$ in place of $q$. Put $h=s^{4/3}$ and $L(P)=s^{2/3}P^{1/3}$. The additive operator $L$ sends a term of exponent $d$ to exponent $\ell(d)=1+(d-1)/3$ with unchanged coefficient. Write $o_{>d}$ for an unspecified polynomial all of whose terms have exponent strictly greater than $d$.

For $k\ge1$, (1) becomes
$$
\begin{aligned}
X' &= X+L\big(V(V-U)\big)-h+o_{>4/3},\\
V' &= Y-Y(0)^4 h+o_{>4/3}.
\end{aligned} \tag{4}
$$

Indeed $Y^2-X^4=V(V-U)$ in characteristic three, $X(0)=-1$, and $x^5$ contributes exactly $-h$ at the endpoint. In the second comparison the term $(x')^2$ disappears upon forming $V'$. Always $U(0)=1$, $V(0)=k+1$.

**Three-step lemma.** Suppose $k\equiv2\pmod3$ and $V$ starts with $c s^d$, $1<d\le2$. Then both $Y''$ and $V'''$ start with $c s^{\ell^2(d)}$.

*Proof.* Write $a=\ell(d)$ and $b=\ell(a)$, so $1<b<a\le4/3$ and $a<d$. Initially $Y(0)=1$. The first line of (4) gives
$$
X'-X=-c s^a-h+o_{>a},\qquad
U'-U=-c s^a-h+o_{>a}
$$
since $X'+X$ has constant $-2=1$. The second line gives $V'=U-h+o_{>a}$. Therefore
$$
V'-U'=c s^a+o_{>a}.
$$
The two $-h$ corrections must be retained when $d=2$. Since $V'(0)=1$, a second application of (4) gives $U''-U'=c s^b+o_{>b}$. Meanwhile $V''=Y'+o_{>b}=V'+U'+o_{>b}$. Consequently
$$
Y''=V'+U'+U''+o_{>b}
=(V'-U')+(U''-U')+o_{>b}
=c s^b+o_{>b}.
$$
The equality in the middle uses $3U'=0$. Finally $V'''=Y''+o_{>b}$ by (4). This proves the lemma.

**Finite seed.** The following is the entire small calculation needed for the main result. For the all-ones input through position six, keep the original lift $p_0=2+s$. For $i=1,\ldots,6$ take the coefficientwise residues $0,1,2$ of

$$
p_i=\left(1+(1+s)^{3^i}+\sum_{j=1}^i3^j
 -\sum_{j=0}^{i-1}3^j p_j^{3^{i-j}}\right)/3^i \pmod3.
$$

Compute modulo $s^{55}$ throughout. These are integer divisions before reduction, valid by the lift estimate in §2. Removing the constants from $p_5,p_6$ gives

$$
\begin{aligned}
x_2 &\equiv -s^{18}-s^{24}+s^{28}+s^{30}+s^{34}-s^{36} &&\pmod{s^{37}},\\
y_2 &\equiv s^{36}-s^{42}+s^{46}-s^{48}-s^{52}-s^{54} &&\pmod{s^{55}}.
\end{aligned}
$$

Thus $y_2-x_2^2\equiv-s^{54}\pmod{s^{55}}$, or $V_2$ starts with $-s^2$. [verify.py](verify.py) checks this table with schoolbook integer arithmetic, independently of the accelerated driver.

**Conclusion.** Iterating gives $d_j=1+9^{-j}$ with coefficient $-1$ in $V_{3j+2}$. Undoing the normalization, $o(y-x^2)=4q+q d_j$. Formula (3) gives
$$
M_k=8q+q d_j=9q+3^{j+2},\qquad \operatorname{lc}(R)=+1.
$$
The upper endpoint $10q$ is attained at $j=0$. Three steps multiply $q$ by 27 and divide $d_j-1$ by 9. This is precisely $E_{k+3}=3E_k$.

## 5. One additional initial one

For $1^{2k+1}2$ write $R_{\rm odd}=B-A^3$ at $1+s$. In the sibling formula use $(a,b,c)=(y,x',y')$. Equation (1) now gives
$$
R_{\rm odd}=y^4-y^2 x'\qquad\text{strictly below }18q.
$$
Here $y'$ contributes $-y^4$ as well as $(x')^2$, and all discarded terms have order at least $18q$.

* If $k\not\equiv1\pmod3$, $y$ has order $4q$ and $x'$ has order $6q$ with negative sign. The result is $14q$ with positive sign.
* For $k=3j+4$, $j\ge0$, apply the $Y''$ part of the lemma starting at $k-2$. Thus $o(y)=5q+3^{j+2}$ with negative sign. It follows that $o(R_{\rm odd})=16q+2\cdot3^{j+2}$ with positive sign. This is strictly below $18q$.
* At $k=1$ the short word `1112` has order 56 and negative sign by the same integer calculation as the seed, with input digits `111200` after the initial 1, balanced 2 and cutoff 56. This exceeds $18q=54$ and disproves extrapolation of the second formula to $j=-1$ (which would give 54 with positive sign).

This separates a shared source of tripling from the baseline, sign exceptions and residue class particular to each ending.

## 6. Two zeros give the third residue class

A further consequence is that for $1^{2k}00$ the order of $B-A^3$ is
$$
\begin{cases}
18 & k=0,\\
14q & k\not\equiv0\pmod3,\\
16q+2\cdot3^{j+2} & k=3j+3,\ j\ge0 .
\end{cases}
$$
Every leading sign is positive. In particular, for $k\ge1$ this order is exactly one third of the odd-prefix order of §5 at index $k+1$.

**Proof.** Put $n=2k+1$, $P=A_{1^{2k}0}$, $T=B_{1^{2k}0}$ and $H=P+T=A_{1^{2k}00}$. Compared with the all-ones input, the centered output entries starting at position $n$ now have the form $1+x,P,H,\ldots$ with constants $1,0,0,\ldots$. Indeed $P=B_{1^{2k}}+A_{1^{2k}}=1+y+(1+x)^2+1+x=y+x^2$. Subtract the two centered ghost equations (each with its own constant removed) at $n+2$, and use the comparison at $n+1$ to subtract $P$. This gives, with balanced lifts understood,
$$
T\equiv x'+D_1(-1,x)-D_1(1,x)+F_1(-1,y)-y-F_1(0,P).
$$
Here $F_r(0,Z)=Z^{3^r}/3^r$. Consequently $T=x'+O(s^{8q})$, proving also that $R$ for the single-zero ending always starts at $6q$ with negative sign. The same subtraction at $n+3$ minus that at $n+2$ gives
$$
B_{1^{2k}00}\equiv y'+D_2(-1,x)-D_2(1,x)
 +D_1(-1,y)-D_1(0,P)+F_1(-1,x')-x'-F_1(0,H).
$$

Strictly below $18q$ the two $D_2$ terms give $x^6$, and $D_1(-1,y)$ gives $y^4$. The remaining terms after $y'+x^6+y^4$ are
$$
-(x')^2+\frac{P^3+(x')^3-H^3}{3}.
$$
Use $H=\tilde P+\tilde T$ as lift and take lifts of $T,x'$ agreeing below $8q$. Then $((x')^3-T^3)/3$ has no terms below $20q$. Expanding the other cubes **before reduction** leaves $-P^2T-PT^2$, and we retain both terms since the second can occur below $18q$. Using (1) and $H^3=P^3+T^3$ in the field gives
$$
B_{1^{2k}00}-H^3=-P^2T-PT^2\quad\text{strictly below }18q
$$
since $y^3+x^6=P^3$. When $o(P)<6q$ the first product wins.

Now $P$ has coefficient $k$ at $4q$. At $k=3j+3$ its normalized form $Y+U=V-U$ is exactly the intermediate $V'-U'$ in the three-step lemma starting at $k-1$. Thus $o(P)=5q+3^{j+2}<6q$, giving the stated exceptional order. The $k=0$ endpoint follows by the integer check for `00` through 18.

**Other continuations.** Appending a unit $b=\pm1$ after $w_k$ destroys the excess. Write $A=A_{w_k}$, $G=B_{w_k}-bA^2=A_{w_k b}$. The centered outputs from position $n$ are $x,b+A,G,\ldots$. The same subtraction gives
$$
B_{w_k b}\equiv y'+D_2(-1,x)-D_2(0,x)
+D_1(-1,y)-D_1(b,A)+F_1(-1,x')-x'-F_1(0,G).
$$
Through $8q$ only $-D_1(b,A)$ contributes, giving $bA^4$. As $o(G)=4q$, the new residual has order $8q$ and sign $b$. The unit hypothesis matters for the scalar estimate.

For the suffix `20`, use $G=A+B_{w_k}$ and set $b=0$ in the ghost comparison only. Through $10q$ the terms that remain are $(A^3-G^3)/3$. Taking the lift of $G$ to be the sum of the lifts, these reduce through that degree to $-A^2 B_{w_k}$, since $B_{w_k}$ has order $6q$. Thus the second response starts at $10q$ with positive sign, and the residual starts at $6q$ with positive sign from $-G^3$.
