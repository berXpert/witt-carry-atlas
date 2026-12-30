# The third stopping pair

[Joint recovery](README.md) · [First two stops](../sign4/README.md) ·
[Earlier restart](../projective3/transport.md) · [Long tail](tail.md)

Use the [first two stops' notation](../sign4/README.md#input-from-the-prefix-calculation),
including $q=2B-a+2$, $e$, $\lambda$, $\alpha$, $D=s\,d/ds$,
$[c]=O(s^{cB})$, and $J(I,K)=DK/K-DI/I$. Use $E$ from
[C15.16](../derivative/README.md#formula). The symbol $z=X_2$ below
denotes a restart row, separate from the ratio variable $s^2$.

**Research proof.** For $h\ge5$, set $b_*=4B+q+e$. Then
$$
 J(U_3^+,U_3^-)\sim\alpha s^{b_*-E}.
$$
Thus the first term of $H_+-H_-$ has degree $(b_*-E+2)/6$ and
trit $\alpha$ by the [section identity](../contacts3/README.md#prefix-theorem).
For $h=1,2,3,4$ the [seeds](seeds.txt) give signed offsets
$-4,+100,+214,-442$ respectively. At three the extrapolation gives
220 and fails.

## Differentiating the error

Keep $P=DX$, $Q=DY$, $w=Q/P$, $I=Dx$, $R=y+x^2$,
$F=(Dy-(x-x^2)I)/(x^2I)$ as in the [second stop](../sign4/README.md#second-stopping-pair).
Write $l(f)=Df/f$ and $f\simeq g$ for equality through degree
$b_*$ inclusive. We need a leading term where previously a bound
sufficed. We claim
$$
 l(F)\sim A^3D\lambda .                                          \tag{1}
$$
Indeed $o(D\lambda)=B+q+e$ and $b_*<(5+1/18)B$.
With $K_i(u)=K_i(1,u)$ put
$$
 g=\frac{K_2(Z)}{(Z+M)K_1(X)},\quad
 i=\frac{(Y-Y^2)w}{K_1(X)},\quad
 j=\frac{K_1(Y)w}{K_2(X)} .
$$
By [the calculation through the zero](../sign4/README.md#through-the-zero)
$P=(Z+M)DZ$, $M=A^2/(1+\lambda)-Z^2+[5]$, $Z=A+T$,
$o(T)=2B+e$ and $o(\lambda)>B+e$. These give
$$
 M=AT-T^2-A^2\lambda+A^2\lambda^2/(1+\lambda)+[5],\qquad
 DM\sim -A^2 D\lambda .
$$
In the derivative the other costs are at least the minimum of
$a+2B+e$, $a+B+o(\lambda)$, $2B+o(\lambda)+o(D\lambda)$ and
$5B$. Each exceeds $3B+q+e$ since $a>3B/2+2$.

By (5)–(7) of [C15.16](../derivative/README.md#the-zero-and-the-next-three-pairs),
$X=-Z^2+Z^3+[4]$, $x=X^3+X^4+[9]$ and $Y=W^3+A^4W+[7]$.
In class 1, $Y=[13/2]$. In class 0,
$W=-A^2+[5/2]$, so $Y=-X^3+[13/2]$.
In class 2, $o(Y-X^3)=6B+e$. Since $o(w)=4B+e$,
$i,j=[4]$ and
$$
 j-i=(Y^3-X^6Y)w/X^9+[6]\simeq0.
$$
Indeed the first factor has order at least $37B/2$ and in class 2
at least $18B+e$. The margin $9B/2>b_*$ suffices in classes 0,1.
In class 2 use $4B+2e>b_*$ since $e>B/2>q$.

The kernels give
$$
 F=\frac{K_2(X)}{x^2K_1(X)}\frac{1+j}{1+g+i}+[6].
$$
The next older kernel in the numerator costs $27B$ before the
derivative, versus $a+19B$ for the head. In $I$ the next omitted
kernel is the zero kernel of weight 26. The quotient $K_2(X)/K_1(X)$
is a cube. Since $D$ never lowers order, $gi=[6]$ and $-2=1$,
$$
 l(F)\simeq I/x-Dg/(1+g).
$$
Expanding gives
$$
 g=-Z^2+Z^3+Z^5+ZM-Z^2M+[6],\qquad I/x=P(1+Z^2+[3]).
$$
For the first formula use $(1+X)/(1+Z)=1-Z+Z^3+[4]$ and
$X^3=-Z^6+Z^9+[12]$. For the second use
$(1+g+i)X^3/((1+X)x)=1+g+X+[3]$.
Now $D(Z^5)$ and $Z\,DZ\,M$ cost more than $11B/2$ and
$Z^2DM$ also clears $b_*$. Thus
$Dg\simeq (Z+M)DZ+Z DM=P+Z DM$.
Multiplying by $1/(1+g)=1+Z^2+[3]$ leaves
$-Z DM\sim A^3D\lambda$ in the difference, proving (1).

## Reading the two signs

Write $d=Dy/I-x=x^2(F-1)=[15]$, so $DR=Id$.
Put $C=U_2^+/(x^3 Dy)$. The kernels at $x,y$ give
$$
 C=\frac{1-x^6}{(1+x)(x+d)}+\frac{y-y^2}{x^3}+[6]
   =-1+\frac{R}{x^3}-\frac{d}{x^2}+[6].
$$
The omitted kernel at $Y$ costs $54B$ before differentiation.
As $D(R/x^3)=Id/x^3$ costs at least $a+4B>b_*$, we have
$DC\simeq-DF$. At $V_2$ keep $zU_2^+-x^6 Dy$. At $U_3^\pm$ keep
$z^3 U_2^+\pm z^2V_2$. With $z=x^3+[27]$ these give
$$
 U_3^-/(z^2 x^6 Dy)=1+[6],\qquad
 U_3^+/(z^2 x^6 Dy)=-(C+1)+[6].
$$
Indeed the $V_2$ error at $K_2(x)I$ has relative cost 12 in units
of $B$, $K_1(y)+x^6=[48]$, and $t-z^2=[45]$ has relative cost 9.
The next kernel at $U_3$ costs $108B$. The omitted $-z^2 U_2^+$
in $V_2$ costs an extra 18 or more. All these margins exceed six.
Since $C+1\sim R/x^3$ has order $E\le5B/3$ and $F=1+[3]$,
$$
 J(U_3^+,U_3^-)\sim (A^3D\lambda)/(R/x^3).
$$
The leading coefficient of $A$ is $-1$, and that of $R/x^3$
is $-1$ in class 0 and $+1$ in classes 1 and 2, by (6)–(7).
Using the prefix table for $D\lambda$ gives $\alpha$ in all cases.
