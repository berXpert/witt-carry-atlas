# From the first restart derivative to any stopping point

Cycle 3 · Vela coordination · `codex/vela-15-e3` · fetched
`047be55ce10169cf1ab13f80f8565568ffd3112d`.

[Recovery theorem](README.md) · [Weighted check](restart.py) · [Output](restart.txt)

**Transfer lemma.** Use the variables of [C15.16](../derivative/README.md#the-zero-and-the-next-three-pairs),
including $B=2\cdot3^h$, $a=a_h$, $[n]=O(s^{nB})$ and
$\langle n\rangle=O(s^{a+nB})$. For $h\ge4$, every $v\ge1$ and either
terminal sign, the Euler derivative at readout agrees with $U_0$ times
a nonzero series in $s^6$ through relative degree $B-1$. Here agreement
is measured from the order of the product. This permits a common shift
by a multiple of six and multiplication by an arbitrary unit in $s^6$.
Such factors cancel from the quotient of the two residue sections.
All comparisons below use exclusive cutoffs.

## One more weight

The precision $2B-E$ of the [eight-trit proof](../gap/README.md)
can be less than the offset needed for contact. We strengthen the
two critical cancellations. First,
$$
 R=y+x^2=Y^3+[21].
$$
In (1) of C15.16 at $m=d+3$ the old $Z$ row starts at 21,
the zero row at 27 and pre-zero errors at 54 or later by the
[weighted bounds](../recheck/windows.txt). In the rational calculation
$D_1(1,Y)$ vanishes modulo three below 21 since $o(Y)\ge6B$.
The two remaining corrections are $-x^3/3$ and $-\Delta_0(1,X)$.
With $x=X^3+X^4+[9]$, the former contributes $-X^9/3-X^{10}$.
The latter contributes $X^9/3+X^{10}$ after discarding integral
multiples of three (the degree-ten coefficient of $\Delta_0$ is
312455). Combine before reducing, with the same integral lifts as
in C15.16.

Second, $X=-Z^2+[3]$, $U_0=Z\dot Z+\langle2\rangle$ and
$o(\dot Z)=a$. Write $H_1=V_1-(x-x^2)U_1$. The differentiated
ghosts give
$$
 U_1=(X^3-X^4)U_0+Z^9\dot Z+\langle10\rangle,\qquad
 H_1=(X^9-X^{10})U_0+\langle22\rangle.
$$
The $Y$ kernel at $U_1$ costs at least $6B$ on $V_0=\langle4\rangle$.
At $H_1$ it costs $18B$ on the same input. The next older terms come
from the zero with kernel weight 26 at $U_1$ and from $Z$ with weight
27 at $H_1$. All earlier terms clear these cutoffs by the
[run bounds](../cartier/proof.md#exact-recurrence-and-the-lower-bound-at-one).
Using $x^2=X^6-X^7+[15]$ yields
$$
 H_1-x^2U_1=X^6(X^4U_0-Z^9\dot Z)+\langle22\rangle
             =\langle22\rangle.
$$
The last equality uses $X^4=Z^8+[9]$. Discarding the $Z$ kernel
before this step would leave an error at weight 21.

## The three pairs

Consequently $V_1=xU_1+\langle22\rangle$. With a superscript for
the sign of the last input, use $+$ on every internal step. The next
kernels give
$$
\begin{aligned}
 U_2^+&=(xR-x^4)U_1+\langle34\rangle,\\
 V_2&=zU_2^+-x^7U_1+\langle52\rangle,\\
 U_3^-&=z^2x^7U_1+\langle88\rangle,\qquad
 U_3^+=-z^2x^4RU_1+\langle88\rangle .
\end{aligned}
$$
Indeed $K_1(1,x)=x^3-x^4+[30]$ and
$K_0(1,y)=y-y^2$ with $y=-x^2+R$. At $V_2$ use
$K_1(1,y)=-x^6+[48]$ and $K_0(1,z)=z-z^2$. At $U_3^\pm$ use
$z^3 U_2^+\pm z^2 V_2$ since $t=z^2+[45]$ and $z=x^3+[27]$.
Substitution cancels the two $x^7$ terms for the internal sign.
The next omitted kernels at the three steps already cost
$54B,54B,108B$ before differentiation, respectively. Here $a<2B$.
The [polynomial check](restart.py) keeps independent errors at each
cutoff and uses the binomial kernels of the [independent review](../recheck/windows.py).

For transfer we have $U_1^\pm=X^3U_0+\langle9\rangle$ and
$U_2^-=-x^3U_1+\langle31\rangle$ by C15.16. In the other expressions
$x,z$ agree with cubes to relative precision $2B,9B$. For $U_3^+$,
$R$ is a cube to relative precision $3B-E$, and the displayed
remainder has the same margin, since $o(U_3^+)=a+85B+E$.
Here $E\le5B/3$.

For a positive stop at the **second** pair, use
$$
 R-x^3=(Y-X^3)^3+[21],\qquad
 o(R-x^3)=18B+E',\qquad
 E'=\begin{cases}
 3B/2+9\cdot3^{(h+1)/3}&h\equiv2\pmod3,\\
 0&\text{otherwise}.
 \end{cases}
$$
This follows from (6) of C15.16 or the [terminal sign proof](../recheck/README.md#changing-the-last-sign).
On the exceptional branch $h\ge5$, the ratio $E'/B$ is at most its
value $5/3$ at five. The margin $3B-E'$ holds for the factor and
for the error in $U_2^+$ since its order is $a+31B+E'$.
All retained cube factors are cubes of even series. Thus all three
stopping points and the internal third step transfer with margin at
least $B$.

## Uniform tail

Starting at $U_3^+$ the triple calculation of
[C15.20](../gap/README.md#ordinary-and-exceptional-pair-updates)
applies at scale $r=27B$, then at successive powers of three times
this scale. Its estimates give margin at least $r$ on a triple start
and greater than $2r/9$ at each of the following positions. The
terminal third step also reuses the preceding second position, whose
margin exceeds $2(r/3)/9$. Every such margin exceeds $B$. Composition
preserves the minimum relative precision since the retained factors
all have nonzero heads. This proves the lemma.

For $h=4$ we also use this tail directly from $U_3^+$ through offset
172, since $27B=4374$ there. For $h=1,2,3$ the same tail from the
[C15.16 seeds](../derivative/README.md#finishing-the-induction)
suffices through 16 even at $27B=162$. No claim about the first three
transfers at those smaller $h$ is required.
