# An exact 9/8 jump in ternary Witt addition

## The repeating word

Read interiors from low to high coordinate index. Work in ordinary 3-typical Witt addition over $\mathbb F_3[t]$, with $t$ formal. Let $U(w)$ be the final coordinate response of $(1,w,0)+[t]$. Write
$$
A=U(w),\qquad B=U(w0)-U(w),\qquad
d=\operatorname{ord}_t A,\qquad e=\operatorname{ord}_t B,\qquad r=e/d.
$$

For the seed 1 the pair is $(2,4)$. For every $k\ge1$ the following is the proposed exact law.
$$
\boxed{w_k=1(20111)^k,\qquad (d_k,e_k)=12^{k-1}(24,54).}
$$
Here the exponent means concatenation. The ratio jumps from 2 to $9/4$ on the first copy and stays at $9/4$ at every subsequent block boundary. The intermediate values still move. The word has length $1+5k$ excluding the outer digits.

| Copies | Digits | $d$ | $e$ | $r$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 2 | 4 | 2 |
| 1 | 6 | 24 | 54 | $9/4$ |
| 2 | 11 | 288 | 648 | $9/4$ |
| 3 | 16 | 3,456 | 7,776 | $9/4$ |
| 4 | 21 | 41,472 | 93,312 | $9/4$ |

All five rows were checked directly by the integer ghost equations. The argument below is for arbitrary repetitions. It has not been externally reviewed or formalized.

## Where the multiplier enters

For a nonzero digit $b$, the exact identity is $U(wb)=B-bA^2$ in $\mathbb F_3[t]$. It follows by differencing the two ghost recurrences with the latest input digit changed from 0 to $b$. The leading coefficient of $A^2$ is 1. At $r=2$ the cancelling choice is therefore $b=[t^{2d}]B$. Below 2 the term $B$ leads, and above 2 the square leads for both unit choices. A zero instead gives $A+B$.

| Interior | $d$ | $e$ | $e/d$ |
|---|---:|---:|---:|
| 1201 | 8 | 16 | 2 |
| 12011 | 18 | 24 | $4/3$ |
| 12012 | 16 | 24 | $3/2$ |
| 120111 | 24 | 54 | $9/4$ |
| 120121 | 24 | 48 | 2 |

At 1201 the cancelling digit is 1. The tie at degree 16 is removed and degree 18 survives. One further 1 puts both branches at $d=24$, while their change orders are $3\cdot18$ and $3\cdot16$. This explains why the very same factor $18/16=54/48=9/8$ survives in the ratios. At 120111 either unit produces $(48,72)$, then one more unit produces $(72,144)$. The tie has returned.

The digit 1 does not always cancel at a tie. For example, from the seed 1 the extension 11 gives $(5,6)$ while 12 gives $(4,6)$. The first digit 2 of the block declines that initial cancellation.

## Proof of the repeating block

### Residual rows

Use integral lifts $b_i=0,\pm1$ for digits and $u_i$ for responses, with $u_0=t$. At the next coordinate $\ell$ define
$$
P_i(z)=z^{3^i}/3^i,\quad
L_i(b,z)=((b+z)^{3^i}-b^{3^i})/3^i,\quad C_i(z)=L_{i+1}(1,z)-L_i(1,z),
$$
$$
R_j=P_{\ell+j}(t)-\sum_{i<\ell}L_{\ell+j-i}(b_i,u_i),\quad
a_0=R_0,\quad a_j=R_j-R_{j-1}\quad(j\ge1).
$$
The ghost equations give $A=a_0$ modulo 3 and $B=a_1-P_1(A)$ modulo 3. Positive row $i$ shifts to $a_{i+1}-C_i(A)$ after 1, to $a_{i+1}+C_i(-A)$ after 2, and to $a_{i+1}+P_i(A)-P_{i+1}(A)$ after 0.

Compare rational coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$. Order is the first degree outside that subgroup. Keep fractions together until combined. Lifts of responses can be changed by multiples of 3 since cubing gains at least one digit of precision.

The first powers of $C_{2s},C_{2s+1}$ are respectively $+z^{2\cdot3^s},-z^{4\cdot3^s}$. The scalar coefficient argument appears in section 4 of previous/witt-density.md. Briefly, compare the two normalized binomial coefficients via $(-1)^{k-1}\prod_{1\le h<k}(1-3^i/h)/k$. If $\lfloor\log_3(k-1)\rfloor+v_3(k)<i$ for $k>1$, their difference vanishes modulo 3. Through the given powers this leaves the endpoints and, for odd $i=2s+1$, $k=3^{s+1}$. There the two top denominators $3^s,2\cdot3^s$ gain a factor of 3 from $1+1/2$. At each endpoint only one top denominator remains, giving the stated unit. The linear term cancels and $i=0$ follows by expansion.

### The suffix 0111

Suppose a word has orders $(m,n)$ with $3/2\le n/m<5/3$. Assume odd rows $2s+1$ have order exactly $3^s n$ with unit leading coefficient and positive even rows $2s$ have order at least $3^s m$. Then
$$
\boxed{(d,e)(w0111)=(6m,9n).}
$$

To see this, after the first zero call the new response $x$, rows $b_i$ and zero change $j$. Then $x$ has order $m$, $j$ has order at least $3m$, and $b_{2s}$ for $s\ge1$ has exact order $3^s n$. Odd rows $b_{2s+1}$ have order at least $3^{s+1}m$. These follow from the zero shift, since $3^{2s}m>3^s n$ for $s\ge1$.

Use $O_c$ for terms in degrees at least $cm$. After 01 the response is $V=j-x^2$, of order $2m$. Its zero change starts at $4m$ because $C_1$ starts with $-z^4$ and $b_2$ has order $3n>4m$. This is the tie. After 011 the response is
$$
W=b_2-C_1(x)-P_1(V)-V^2=b_2+O_5.
$$
Here $C_1(x)=-x^4+O_5$, $V^2=x^4+O_5$ and $P_1(V)$ begins at weight 6. Thus $W$ has order $3n<5m$.

At this point row $i$ is $c_i=b_{i+2}-C_{i+1}(x)-C_i(V)$. Each odd row $2s+1$ has exact order $6\cdot3^s m$ from the correction at $x$. The other two terms start at or above $9\cdot3^s m$ and $8\cdot3^s m$. Each positive even row $2s$ has order strictly above $4\cdot3^s m$. The two leading correction terms cancel there since $V$ begins with $-x^2$ and the incoming row starts later.

For row 2 we need more precision. Direct binomial expansion gives $-C_3(x)=x^{12}+O_{15}$ and $C_2(V)=V^6+O_{16}=x^{12}+O_{15}$. For the last equality use $V^3=j^3-x^6$ in characteristic 3. Hence $c_2=b_4+O_{15}$ has exact order $9n<15m$.

On appending the last 1, the new response has order $6m$ from $c_1$, earlier than $W^2$ or $P_1(W)$. The new first positive row has order $9n$ from $c_2$, earlier than $C_1(W)$ of order $12n$. Subtracting the response cube divided by 3 does not affect this order since $9n<18m$. This proves the formula.

At this output the positive even rows $2s$ have exact order $6\cdot3^s m$ from $c_{2s+1}$ and the odd rows $2s+1$ have order strictly above $12\cdot3^s m$. Indeed the respective unit correction orders are $6n\cdot3^s$ and $12n\cdot3^s$. These inequalities will close the induction.

### Repeating 20111

Appending 2 now gives a response of order $12m$ since the square wins. The odd rows shift from even rows and have exact order $18\cdot3^s m$ because the competing corrections start at $24\cdot3^s m$. Positive even rows have order at least $12\cdot3^s m$. This restores all hypotheses of the 0111 calculation with ratio $3/2$. The same argument works with 1 instead of 2.

The first entry to this induction is 12. Its pair is $(4,6)$. For completeness, the empty response is $-t-t^2$, and the response after 1 begins with $-t^2$. At 12 row $2s+1$ has its unique minimum $6\cdot3^s$ from the correction for the first interior digit. The shifted initial term and last correction start at $12\cdot3^s$ and $8\cdot3^s$. Even rows $2s$ for $s\ge1$ have order at least $4\cdot3^s$ by the same shifts. After the first 0111 the pair is $(24,54)$. Each additional 20111 multiplies both orders by 12.

## The earlier limit approaching 2

For an input $q=e/d$ strictly between $9/5$ and 2 with odd row orders $3^s e$ and even row orders $3^s d$, appending 2 sends $(d,e)$ to $(e,3d)$. The correction costs in the positive rows are $2d\cdot3^s$ and $4d\cdot3^s$, so the shifted leading orders survive. Now $3/2<3/q<5/3$. Apply the 0111 formula to get
$$
(d',e')=(6e,27d),\qquad r'=\frac{9}{2q}.
$$
For the previously studied $E_k$ starting from 12, the input is
$$
q_k=2-\frac{7}{18\cdot2^k}.
$$
These values lie above $9/5$ for every $k\ge1$. The positive even row orders are exact here because the shift in the last step of $E_k$ inherits the preceding even rows two places higher, with corrections strictly later. See previous/witt-647.md for the block proof. Thus
$$
r\big(12\,0(10)^k1222011\,20111\big)
=\frac{9}{2q_k}
=\frac{81\cdot2^k}{36\cdot2^k-7}
\ \downarrow\ \frac94.
$$
The multiplier $9/(2q_k^2)$ tends to $9/8$. At 2 the leading terms tie, so the extension at equality requires checking which digit cancels. Above 2 the square wins and the repeated block computation applies to the states constructed here.

A further finite observation is $r(10211101)=27/16$ and $r(102111010111)=972/384=81/32$. This is the next numerical rung $(9/4)(9/8)$. It uses a separate starting word. The proof of the 0111 formula above only covers inputs below $5/3$, so this example was checked separately by the ghost equations.

## Reproduction

Use Python 3 and GNU C++17 with GMP, with assertions enabled.

~~~sh
python examples.py
g++ -O3 -std=c++17 direct.cpp -lgmpxx -lgmp -o direct
./direct < cases.txt > fresh.txt
diff -u cases.txt fresh.txt
~~~

All 36 comparisons passed. The C++ program uses the input word and the larger predicted order as a cutoff. It computes the coordinates by the integer ghost equations, then finds the first nonzero coefficient of the response and the first degree at which the next response differs. Both must match. The largest degree checked is 93,312. The optional plot uses Matplotlib. The previous folder contains the two earlier arguments and their symbolic checks for reference. The exact repetition proof here does not depend on the earlier density or 647 conclusions.

