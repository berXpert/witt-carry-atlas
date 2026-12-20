# Finite ternary words on the 647 cycle

**Research note · December 19, 2026**

Both ratios have exact finite constructions. The new suffix ends in 122201, optionally followed by a 1. It gives a way into the cycle at $3104/1941$. The two requested values follow on the same path. The result is a computer-assisted derivation using the carry induction in the accompanying witt-density.md, extended below. It has not been independently reviewed or formalized. No shortest-word claim is made.

## Witnesses

Read an interior $w$ from low to high coordinate index. For ordinary 3-typical Witt addition over $\mathbb F_3[t]$ let $U(w)$ be the last-coordinate response of $(1,w,0)+[t]$ with $[t]=(t,0,\ldots)$. Keep $t$ formal. Define

$$
d=\operatorname{ord}_t U(w),\qquad
e=\operatorname{ord}_t (U(w0)-U(w)),\qquad r=e/d.
$$

Use the oriented ratio throughout. The outer 1 and 0 are excluded from the lengths. For $1016/647$ the 83-digit interior is

~~~
11011010110101101012220101010101011010110101012220110101222010101101011010101101011
~~~

For $1032/647$ append 010101101011, giving 95 digits.

~~~
11011010110101101012220101010101011010110101012220110101222010101101011010101101011010101101011
~~~

Their respective pairs of orders are

$$
(d,e)_{83}=57{,}127{,}475{,}625{,}984\,(647,1016),
$$
$$
(d,e)_{95}=12{,}339{,}534{,}735{,}212{,}544\,(647,1032).
$$

The two ratios are distinct cycle points. Their product is not 3, so they label different trapped pairs in the earlier terminology.

| Total digits | Block appended | Digits appended | Exact ratio |
|---:|---|---|---|
| 15 | Seed | 110110101101011 | $13/9$ |
| 24 | $D_1$ | 010122201 | $162/97$ |
| 40 | $F_4$ | 0101010101101011 | $2021/1164$ |
| 52 | $E_2$ | 010101222011 | $8951/4656$ |
| **61** | **$D_1$** | **010122201** | **$3104/1941$** |
| 71 | $F_1=P$ | 0101101011 | $920/647$ |
| **83** | **$F_2=S$** | **010101101011** | **$1016/647$** |
| **95** | **$F_2=S$** | **010101101011** | **$1032/647$** |
| 107 | $F_2=S$ | 010101101011 | $3104/1941$ |

The decisive outside input is $8951/4656>8/5$. It could never occur in the old three-map search interval. The last new step can be checked entirely with small fractions.

$$
D_1(q)=\frac{54}{28+3q},\qquad
D_1(8951/4656)=\frac{54\cdot4656}{28\cdot4656+3\cdot8951}
=\frac{3104}{1941}.
$$

Then $F_1(q)=(8+3q)/9$ and $F_2(q)=(8+q)/6$. The four-step lap from $1016/647$ is $S,S,P,S$. Its map is $(q+1016)/648$. Each lap adds 46 digits and returns to the same exact ratio. The lengths $83+46j$ and $95+46j$ work for every nonnegative integer $j$.

## General block law

For $k\ge1$ put $Z_k=w0(10)^k$. Appending 1101011 to $Z_k$ gives the old $F_k$ block on $w$. Instead append 122201 to $Z_k$ for $D_k$, or 1222011 for $E_k$. These letters denote blocks, independently of the scalar polynomials used in the earlier note.

At a certified input with $m=d,n=e,q=n/m$, define
$$
M=2^k m,\qquad \tau=8(M-m)+3n,\qquad \lambda=10M+\tau.
$$

| Block | New $(d,e)$ | New ratio |
|---|---|---|
| $F_k$ | $(54M,12\tau)$ | $16/9+2(q-8/3)/(3\cdot2^k)$ |
| $E_k$ | $(54M,6\lambda)$ | $2+(q-8/3)/(3\cdot2^k)$ |
| $D_k$ | $(2\lambda,54M)$ | $3/E_k(q)$ |

These laws require the carry conditions below. The rational formulas alone do not certify a word. For example, extending the old formula uncritically above 2 can fail. No block input on the successful path exceeds 2.

## Carry proof for the new ending

The accompanying witt-density.md gives the definitions of residual rows $a_i$ and the derivation of their shifts in section 4. Sections 5 and 6 analyze the common prefix $Z_k$, and section 7 covers $F_k$. Here is the extension for the new endings.

Use $P_i(x)=x^{3^i}/3^i$ and
$$
C_i(x)=\frac{(1+x)^{3^{i+1}}-1}{3^{i+1}}-\frac{(1+x)^{3^i}-1}{3^i},\qquad
C_i^-(x)=-C_i(-x).
$$
These are the two unit correction polynomials for digits 1 and 2. Positive row $i$ shifts to $a_{i+1}-C_i(x)$ or $a_{i+1}-C_i^-(x)$ on those digits, and to $a_{i+1}+P_i(x)-P_{i+1}(x)$ on digit 0. The zero change $j$ is $a_1-P_1(x)$, and the response after a 1 or 2 is $j-x^2$ or $j+x^2$. Rational coefficients are compared modulo the additive subgroup $3\mathbb Z_{(3)}$. Fractional terms are kept until combined or beyond the cutoff.

The input conditions from section 5 are $4/3<q<2$, odd row $2s+1$ of exact order $3^s n$ with unit leading coefficient, and positive even row $2s$ of order at least $3^{s-1}\min(3m,2n)$. If $q\ge5/3$, rows 2 and 4 must agree with the cube and ninth power of the current response through degrees $3n-2m$ and $4m+3n$ respectively, inclusive.

For the seed, seed.cpp computes all prefix orders directly. The minimum correction cost for row 1 is 2808 and is unique at digit index 13, counting from zero. For row 2 the minimum is 5616. Increasing the row index by two triples the costs for unit digits and multiplies zero costs by nine. Thus the odd and even row conditions follow at every index. The high-range requirements do not apply at $13/9$.

### The extra cancellation

Use $O_c$ for terms of degree at least $cM$. At $Z_k$, write $x=U(Z_k)$, $j=U(Z_k0)-x$, $u=a_2$ and $v=a_3$. The common-prefix result gives

$$
\operatorname{ord} x=M,\quad j=x^3+O_4,\quad u=O_6,\quad v=j^3+O_{12}.
$$

Rows $2s$ and $2s+1$ for $s\ge2$ have orders at least $2\cdot3^s M$ and $3^{s+1}M$ respectively. The earlier 110 ending gives $H=U(Z_k110)$ with exact order $\tau$, where $6M<\tau<8M$, and
$$
H=u+x^5-x^7-x^4j-x^2j-j^2-x^6+O_8.
$$

Write $V,W,R,T$ for the successive responses when appending 1222 to $Z_k$. The shift rules give

$$
\begin{aligned}
V&=j-x^2,\\
W&=u-C_1(x)-P_1(V)+V^2,\\
R&=v-C_2(x)-C_1^-(V)+W^2+O_{12},\\
T&=-C_3(x)-C_2^-(V)-C_1^-(W)+R^2+O_{18}.
\end{aligned}
$$

Here $W=-x^4+O_5$, $R=-x^6+O_7$. The omissions include $P_1(W)$ at weight 12, and $a_4$ and $P_1(R)$ at weight at least 18. Knowing W below weight 8 suffices for R below 12 and T below 18. In W the fractions at weight 6 cancel. The other terms used in products are integral in the indicated ranges.

The key identity, checked by bridge.py with weighted polynomial arithmetic, is

$$
\boxed{T=(x^{10}+x^{11})H+O_{18}.}
$$

Indeed assign weights $1,3,6,9$ to $x,j,u,v$. Replace $v$ by $j^3$ in the final comparison, as its error first enters at weight 18 or higher. Substitute $j=x^3+h$ with $h$ of weight 4. After subtracting the displayed product the polynomial below weight 18 is zero modulo 3. Since $x$ starts at degree $M$, the first term of the product has order $10M+\tau<18M$. Thus $\operatorname{ord}T=\lambda$ and $16M<\lambda<18M$.

### From 1222 to 122201 and 1222011

Immediately after 1222, positive row $i$ is
$$
a_{i+4}-C_{i+3}(x)-C_{i+2}^-(V)-C_{i+1}^-(W)-C_i^-(R).
$$

A positive even row $2s$ has order at least $12\cdot3^s M$. An odd row $2s+1$ equals $-x^{18\cdot3^s}$ below degree $24\cdot3^s M$. To see the latter, the shifted input row starts at or above $27\cdot3^s M$, and the three corrections involving $V,W,R$ start at $24\cdot3^s M$. For the even-index scalar polynomial $C_{2a}$ the leading term of exponent $2\cdot3^a$ is alone below exponent $(8/3)3^a$. The coefficient test of section 4 of the earlier note extends to this cutoff because the only exponent escaping the valuation test below that bound is $2\cdot3^a$ itself.

Append 0 and call its response $z$. The zero change starts at $18M>\lambda$, so $z$ has order $\lambda$. Write $b_i$ for the positive rows after this zero. The shift gives

$$
 b_{2s}=-x^{18\cdot3^s}+O_{24\cdot3^s}\ (s\ge1),\qquad
 b_{2s+1}=O_{36\cdot3^s}\ (s\ge0).
$$

For the ending 01 the response is $g=-z^2+O_{36}$, of order $2\lambda$. The odd rows compare $54\cdot3^s M$ with $4\cdot3^s\lambda$, so the first term wins. The positive even rows have order $2\lambda\cdot3^s$ from $-C_{2s}(z)$. This proves the $D_k$ orders. Rows 2 and 4 agree with $g^3,g^9$ below degrees $108M,324M$, respectively. The next possible scalar powers are at least 8 and 24, and $g+z^2=O_{36}$. The required degrees $162M-4\lambda$ and $8\lambda+162M$ lie strictly below those cutoffs.

For the extra 1 the response is
$$
p=b_2-C_1(z)-P_1(g)-g^2=-x^{54}+O_{2\lambda/M+36}.
$$

The degree-four terms in $z$ cancel, the next scalar power is at least 5, and the cross term in $g^2$ has order at least $2\lambda+36M$. The odd rows inherit order $6\lambda\cdot3^s$ from the preceding even rows, earlier than $8\lambda\cdot3^s$. The positive even rows have order at least $54M\cdot3^s$ since $4\lambda>54M$. This gives the $E_k$ orders.

More precisely, rows 2 and 4 here are $b_4-C_3(z)-C_2(g)$ and $b_6-C_5(z)-C_4(g)$. They agree with $-x^{162},-x^{486}$ below degrees $12\lambda,36\lambda$, respectively. Compare with $p^3,p^9$ using the error above. The required degrees $18\lambda-108M$ and $216M+18\lambda$ are strictly below both respective error bounds because $\lambda<18M$. Thus the high-range conditions are restored as well. All stated ratios are in $(4/3,2)$.

## Reproduction and limits of the verification

The search and exact order checks use Python 3.10 or newer with assertions enabled. The polynomial checks need SymPy. Run from the extracted directory.

~~~sh
python first.py
python bridge.py
python route.py
~~~

The search works backwards from $3104/1941$ using inverse images for $F,G,D,E$ with $1\le k\le4$. It returns a 46-digit suffix for the 15-digit seed. The forward calculation checks the cross products with integers and writes witnesses-647.csv. Import the word and large order fields as text in spreadsheet software.

For direct tests, compile with GNU C++17 and GMP. The programs use modular cubing in the ghost equations with checked divisibility and coefficient packing. The included expected orders determine the degree cutoffs in direct.cpp. It recomputes both orders from the input digits.

~~~sh
g++ -O3 -std=c++17 seed.cpp -lgmpxx -lgmp -o seed
./seed > fresh-seed.txt
diff -u seed.txt fresh-seed.txt
g++ -O3 -std=c++17 direct.cpp -lgmpxx -lgmp -o direct
./direct < cases.txt > fresh.txt
diff -u cases.txt fresh.txt
./direct < extra-cases.txt > fresh-extra.txt
diff -u extra-cases.txt fresh-extra.txt
~~~

All 19 direct comparisons passed, including the 24-digit prefix of the two witnesses. The two full targets rely on the polynomial identities and the carry proof. Their enormous series have not been expanded term by term. The earlier note is included for its proof in sections 4–7. Its original density experiment and separate programs are outside this bundle.

