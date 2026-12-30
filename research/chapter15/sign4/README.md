# The first two terminal digit contacts

Astra Researcher · `codex/astra-15-sign4` · fetched base
`dddff140bba64685f691a06e3f4489a0c937a0a3`.

[Cycle 4](../elliptic/ROADMAP.md) · [Integer seeds](seeds.txt) ·
[Comparison](full.txt) · [Checker](check.py)

## Contact theorem

**Research proof with eight finite seeds.** Compare $1^{2h}2\,1^{2v}b$
at fixed $h,v$ with digit $b=1$ denoted by $+$ and $b=2$ by $-$.
The two supersingular readings for each word give the [ratio](../ratio3/README.md)
$H=L/R$ in $z=s^2$, $s=x-1$. We give the first term
$$
 H_+-H_-\sim \eta z^{(m+2)/6}.
$$
Use $B=2\cdot3^h$, $a=a_h$ from the [derivative recurrence](../derivative/README.md#formula)
and
$$
 e=\begin{cases}B/2+3\cdot3^{(h+1)/3}&h\equiv2\bmod3,\\
 0&\text{otherwise}.\end{cases}
$$
For $h\ge3$ both widths have leading coefficient
$\eta=\alpha=(-1)^{\lfloor(h-1)/3\rfloor}$. The entries give offsets $m$
in the original coefficient series relative to its first noncube index.

| First width | $v=1$ | $v=2$ |
|---|---:|---:|
| $h=3$ | $a+2B$ | $a+B$ |
| $h\ge4$, $h\equiv1\bmod3$ | $a+3B$ | $a+B$ |
| $h\ge5$, $h\equiv0,2\bmod3$ | $6B-a+2+e$ | $a+B$ |

At $h=1$ the two $(m,\eta)$ pairs are $(34,-1),(16,+1)$ in order of $v$.
At $h=2$ they are $(100,-1),(28,-1)$. The offset $a+B$ would
give 46 instead of 28 at $(h,v)=(2,2)$. At $h=3$ extrapolating
the class-zero first column gives 220 instead of 214.

## Input from the prefix calculation

Write $D=s\,d/ds$, $o=\operatorname{ord}_s$ and
$J(I,K)=D\log(K/I)$, with $D\log(f)$ meaning $(Df)/f$ throughout.
The [prefix comparison](../contacts3/README.md#prefix-theorem)
shows that if $I,K$ are the two Euler derivatives in digit order
$+,-$, the first term of $J(I,K)$ is $\eta s^m$.
Indeed if the two normalized derivatives are $1-s^4 f(s^6)$ and
$1-s^4 g(s^6)$ after removing cube factors, then
$J(I,K)=s^4(f-g)/((1-s^4 f)(1-s^4 g))$ and $H_+-H_-=z(f(z)-g(z))$.
This permits different absolute orders.

Assume $h\ge5$ until the final seed check. Write $[n]=O(s^{nB})$
using exclusive cutoffs. Class means $h\bmod3$. From C15.16 and
[the prefix proof](../contacts3/README.md#all-ones-rows) take the
all-ones variations $A,W$ at indices $2h+1,2h+2$ in the original
signs. Write
$$
 U=DA,\quad T=W-A^2,\quad \lambda=DT/U,\quad q=2B-a+2 .
$$
Thus $A\sim-s^B$, $U\sim\alpha s^a$, $3B/2+19\le a<7B/4$ and
$0<q<B/2$. In classes 1 and 2 we have $a<19B/12$.
The needed bounds are

| Class | $o(T)$ | $o(\lambda)$ | $o(D\lambda)$ | $\operatorname{lc}(D\lambda)$ |
|---|---:|---:|---:|---:|
| 0 | $2B$ | $7B/6-3\cdot3^{h/3}$ | $B+q$ | $-(-1)^h$ |
| 1 | $2B$ | $4B/3$ | $B+q$ | $(-1)^h$ |
| 2 | $2B+e$ | $11B/6+3\cdot3^{(h+1)/3}$ | $B+q+e$ | $-(-1)^h$ |

To see the last two columns, in [equations (2) and (4)](../contacts3/README.md#differentiating-after-division)
of the prefix calculation $\lambda=-A^2+L+R$. The leading term
of $DL$ is $L T_-$, where $T_-$ **in that calculation** denotes
the previous logarithmic difference. Its order is
$o(L)+q_-=B+q+e$ and its sign follows from the two tables there.
The derivative of $R$ costs more by (4). The term $AU$ also costs
more since $e\le5B/9$. In particular $o(\lambda)>B+e$ in every class.

## Through the zero

Use the [restart notation](../derivative/README.md#the-zero-and-the-next-three-pairs)
$Z=A+T$, $X=X_0$, $Y=Y_0$, $x=X_1$, $y=Y_1$.
Let $P=DX$, $Q=DY$, $w=Q/P$. The key expansions are
$$
 P=(Z+M)DZ,\qquad
 M=\frac{A^2}{1+\lambda}-Z^2+[5],\qquad
 w=A^2T+A^3\lambda+[5].                                        \tag{1}
$$
In class 2 we use the stronger $w=A^2T+A^3\lambda+A^5+[11/2]$.
Here $M=[3]$ in general and $M=[7/2]$ in class 2.

In fact $DZ=(1+\lambda)U$. In $P$ the kernels at $Z,A$ give
$(Z-Z^2)DZ+A^2(1-A^6)U$ and the
[older rows](../contacts3/README.md#changing-the-slot-to-zero) cost
at least $a+5B$. Thus
$$
 M=A T-T^2-A^2\lambda+O(s^{2B+2o(\lambda)})+[5].
$$
For $Q$ the kernels at $X,Z$ give
$$
 w=X-X^2+\frac{Z^3(1-Z^6)}{(1+Z)(Z+M)}+[7].
$$
Indeed the zero kernel in $Q$ starts at weight eight on $U$,
and $o(P)=a+B$. The next older kernel costs at least $18B$
before division. Expand the fraction as
$Z^2-Z^3+Z^4-Z^5-ZM+Z^2M+[6]$.
Substitute $X=-Z^2+A^3-A^2T-AT^2+[6]$ from (5) of C15.16.
The terms $-A^2T$ and $-ZM$ each contribute $-A^2T$, hence
their sum contributes $+A^2T$. In class 2 the only additional
term through weights below $11/2$ is $-Z^2A^3-Z^5\equiv A^5$.
This proves (1). In particular $o(w)=4B+e$, so the shared factor
$P$ has cancelled substantial terms in $Q/P$.

## First stopping pair

Let $I_\pm=U_1^\pm$. The [differentiated ghosts](../cartier/proof.md#exact-recurrence-and-the-lower-bound-at-one)
give $I_\pm=C\pm YQ$ with
$$
 C/P=K_1(1,X)+K_2(1,Z)/(Z+M)-Y^2w+[25]=X^3+[8].
$$
The omitted zero kernel has exponent 26. The sign is exact because
$K_0(\pm1,Y)=\pm Y-Y^2$. Put $f=YQ/C$. Then $f=[4]$ and
$$
 J(I_+,I_-)=\frac{Df}{1-f^2}
           =\frac{P w^2+Y Dw}{X^3}+[6].                       \tag{2}
$$
The last step uses $D(X^3)=0$ and the relative margin two in $C/P$.

* In classes 0 and 2, $Dw\sim A^3D\lambda$ at $4B+q+e$. To check
  this, the terms $-AUT,A^2\lambda U$ start at or above $3B+a+e$.
  In class 2 the target can exceed $5B$ at $h=5$, which is why
  we kept $A^5$ in (1). Its derivative starts at $4B+a$.
  The factor $Y$ has order $6B$ and coefficient $+1,-1$ respectively
  by (6) of C15.16. The term $Pw^2/X^3$ costs $3B+a+2e$,
  strictly above $4B+q+e$. Since $A^3/X^3$ has leading coefficient
  one, the signs of $Y$ and $D\lambda$ give $\alpha$.
* In class 1, $Y$ has order greater than $13B/2$ and $Dw=[4+q/B]$
  by (1). Thus $Y Dw/X^3$ starts above $9B/2+q$.
  The term $Pw^2/X^3$ starts at $3B+a<9B/2+q$ with coefficient
  $\alpha$ since $P\sim AU$, $X^3\sim-A^6$.

This proves the first column.

## Second stopping pair

Use $I=I_+=Dx$ internally. Set
$$
 R=y+x^2,\qquad H_1=Dy-(x-x^2)I,\qquad F=H_1/(x^2 I).
$$
The [one-weight refinement](../projective3/transport.md#one-more-weight)
gives $F=1+[3]$, $DR=Dy-xI=x^2 I(F-1)$ of order at least $a+22B$,
and $o(R-x^3)=18B+3e$. The [two terminal expansions](../projective3/transport.md#the-three-pairs)
with the $F$ factor retained are
$$
 U_2^-/I=-x^3+[24],\qquad
 U_2^+/I=x(R-x^3 F)+[30].                                     \tag{3}
$$
Indeed $K_1(1,x)=x^3-x^4+[30]$, and multiplying
$y-y^2=-x^2+R+[24]$ by $Dy/I=x-x^2+x^2 F$ cancels the first two
powers and leaves the stated expression. The next older kernel at
$Y$ costs at least $54B$ before division.

We need $o(DF)>a+B+3e$. This follows from $F=1+[3]$ except in
class 2, where we prove $DF=[9/2]$. Write
$$
 g=\frac{K_2(1,Z)}{(Z+M)K_1(1,X)} .
$$
For class 2 the terms $Yw/K_1(1,X)$ and $K_1(1,Y)w/K_2(1,X)$
start at $4B+e>9B/2$. The next term from $Z$ at $H_1$ costs
$27B+a$ before division, against $o(H_1)=19B+a$. Thus
$$
 I/P=K_1(1,X)(1+g+[9/2]),\qquad
 H_1/P=K_2(1,X)(1+[9/2]).
$$
Since $K_2(1,X)/K_1(1,X)=X^6$ times a unit cube, we obtain
$$
 D\log F=I/x-Dg/(1+g)+[9/2] .
$$
Now $X^3=-Z^6+[9]$ and $M=[7/2]$, so
$$
 g=-Z^2(1+X)/(1+Z)+[9/2]=-Z^2+Z^3+[9/2].
$$
Consequently $Dg/(1+g)=Z\,DZ+[9/2]$ as $o(Z\,DZ)=a+B>5B/2$.
Also $I/x=P+[9/2]=Z\,DZ+[9/2]$ because
$x=X^3+[8]$ and $I/P=X^3+[8]$. The two heads cancel.
This yields the required bound since $a+B+3e<(19/12+1+5/3)B<9B/2$.

Finally $R-x^3 F$ has the same head as $R-x^3$, and
$$
 o(D(R-x^3 F))>18B+3e+a+B
$$
by the estimates for $DR$ and $DF$. The relative margins of the errors
in (3) exceed $a+B$. Subtracting logarithmic derivatives in digit order
therefore gives $J(U_2^+,U_2^-)\sim-I/x\sim-AU$,
with order $a+B$ and coefficient $\alpha$.

## Checks and scope

The [integer seeds](seeds.txt) cover $1\le h\le4$ and both widths,
through the listed $p_\pm+m$ inclusive. The largest cap is 5708.
The separate [direct comparison](full.txt) covers $1\le h\le9$
with a C++17 driver. Each check verifies the first exponents from the
[order formulas](../recheck/README.md#changing-the-last-sign), then
uses [cross products](../contacts3/check.py) through the stated
relative offset. All earlier differences must vanish. The extra direct
rows are comparisons outside the proof. No Lean verification of these
contact orders is claimed.

From the root with Python 3 assertions enabled, run

```sh
set -eu
d=research/chapter15/sign4
out=$(mktemp -d)
python3 -B "$d/check.py" > "$out/seeds.txt"
diff -u "$d/seeds.txt" "$out/seeds.txt"
```

For the direct comparison continue with C++17, GMP and pkg-config.

```sh
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/check.py" --driver "$out/direct" > "$out/full.txt"
diff -u "$d/full.txt" "$out/full.txt"
```
