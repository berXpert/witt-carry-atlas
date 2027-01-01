# Two series retained through arbitrarily many sign pairs

This is part of [the local argument](arithmetic.md). Here the actual series are in characteristic three. The order of a stored number is always the same at the two places. The coefficients used in an equality test are in $\mathbb F_3$. All actual first coordinates have nonzero leading coefficient in $\{1,-1\}$ in the original local variable. A cube root in the perfect closure has the same leading coefficient as the original series.

## 1. Retaining the $9/4$ test under all pairs

Consider flag L with first coordinate $X$, discrepancy $E$ of relative order $9/4$, $E^4\sim u X^9$, and
$$
 \eta=\operatorname{ord}(E^4-uX^9)-9\in[1/4,1/2].
$$
The number $\eta$ is common. These are sufficient **initial** conditions for the direct flag. The assertion after any nonempty list of pairs ending with nonzero label is that $\eta$ exists, is common and lies in $(0,1/4)$. At zero label no tied sign can be requested, but the same pair computation may continue.

Begin with $Y=X$, $H=E$ and cube both references at each pair. For the two current quantities $X/Y$ and $E/Y^2$, retain relative orders strictly below $1/2$. Two sequences of basis terms suffice. Write
$$
 r_i=(1-3^{-i})/2,\qquad
 A_i=Y^{r_i},\qquad B_i=Y^{r_i}(H/Y^2)^{1/3^i},\qquad i\ge0.
$$
Their orders are $r_i$ and $r_i+1/(4\cdot3^i)$, all distinct. Cubing a basis term leaves its index unchanged in the new reference. Multiplying an old basis term by $Y$ shifts it to index $i+1$ in the new reference. Thus if $z$ denotes a shift, the two columns of coefficients start at the identity and both update by
$$
 M=I+z\binom 1b(\ell,cb),\qquad b=\beta-a,\quad\ell=a-cb^2
$$
for each pair $a,c$. To check this directly, set $p=X/Y=1+O(1/3)$ and $q=E/Y^2=O(1/4)$. Equations (2) and (3) of the local argument give
$$
 (p',q')=(p^3,q^3)+Y(1,b)(\ell p+cbq)+O(3/2)
$$
in the old units. For example $p^4$ and $p^7$ equal $p$ through relative orders below $1/2$, and $p^2 q$ and $p^5 q$ equal $q$ there. The nonlinear term $Yq^2$ is exactly at the excluded endpoint. No assumption about the endpoint coefficients is needed.

After $n>0$ pairs, suppose the bottom row of the product were exactly $(0,1)$. Its upper left entry would equal the determinant $\prod(1+a_i z)$, of degree $n$. But the coefficient of degree $n$ in the first column belongs to the last line spanned by $(1,b_n)$. Its lower entry cannot vanish if $b_n\ne0$ and the upper entry is nonzero. This contradiction shows that the bottom series has a first correction after $B_0$. Distinct orders make the correction unambiguous. If its order is $v$ in $(1/4,1/2)$, the fourth power exposes it at relative gap $v-1/4$. The old relative error of the cubed references is at least $1/4$, and the difference between $X^9$ and $Y^9$ has relative gap at least 3. This proves the assertion. It explains why the code may carry one direct flag indefinitely without storing the polynomial product.

## 2. A second coefficient below the column endpoint

Call a T state a residue state if
$$
 E=\delta X^{7/3}+W,\qquad 7/3<\operatorname{ord}W<22/9
$$
with a common order, $\delta\in\mathbb F_3$, possibly zero. By (3), $E'-(\delta+b\ell)(X')^{7/3}=W^3+O(22/3)$, since $X'=X^3+O(4)$. Thus even if the leading coefficient cancels, the known next term survives. Pairs simply add $b\ell$ to $\delta$. A zero exit can use seven if the coefficient is nonzero and inter otherwise. At matching two-zero contact, cancellation of $\delta+1$ leaves $W^3$ before order $15/2$.

One way to produce this state uses a change to $g=-1$ in the repeated return of (6). Use $Y$ for the T before the change, $X$ for the next first coordinate with sign $\beta$, and $h\ne -1$ for the earlier flag. The G first coordinate after the subsequent tie and zero is
$$
 H=(h+1)Y^7+Y^4\Delta_{\rm old}+O(8),\qquad X=-\beta Y^2+O(3)
$$
in $Y$ units. Following G by signs $c,d$ gives
$$
 X'=X^9+O_Y(24),\qquad E'=J'=-cH^6+O_Y(54).
$$
Thus $(E')^3\sim c\beta (X')^7$. When $3<\kappa_{\rm old}<11/3$, the first relative correction in $H^{18}$ has order $9(\kappa_{\rm old}-3)<6$ in the old units. It occurs strictly before any other correction in the comparison. This gives the residue state with $\delta=c\beta$, since the excess in the new relative order of $E'$ is $(\kappa_{\rm old}-3)/6<1/9$. Otherwise the coefficient alone may be kept. The small mark in the code is attached only when this preceding order is available.

## 3. Passing through the interior state I

Consider a tie at T, followed by zero, then two signs $c,d$. Put $x=X$ in the T and use its order as the unit. Denote the first coordinate at G by $H=E+P_0$, with $P_0=x^3+O(4)$. We use two cases of $e=\operatorname{ord}E$.

* At $e=5/2$ require $E^2=\zeta x^5+O(11/2)$, $\zeta=\pm1$. This is used just after a sign out of plus, with the additional precision in [the short tests](jet-tests.md).
* At $e=7/3$ require $V_i-J=O(3)$ and the ordinary column C. Thus for some $\delta=\pm1$ and $D\in\mathbb F_3$,
  $E^3=\delta x^7+D x^{7+1/3}+O(7+4/9)$.
  Indeed (in the notation of the column) $D$ is the coefficient at index two of the slope, since the denominator contributes the first correction to $x^7$. The cap retains these two indices. There is no need to store $D$.

Take any number $n\ge0$ of further sign pairs. Undo their common cubings by taking a $3^n$-th root. In these units let $Y,J_*$ be the resulting first coordinate and slot one. They have orders $9,6e$ and leading terms $x^9,-cH^6$. We prove two strict estimates, respectively
$$
\begin{aligned}
 0&<\operatorname{ord}(J_*^3/Y^5+c\zeta)\le3,\\
 0&<\operatorname{ord}(J_*^9/Y^{14}+c)\le10/3.
\end{aligned}                                                       \tag{7}
$$
These orders are common. The upper bounds are in $x$ units.

### Initial terms and one-pair computation

Put $L=3e+9/2$ and work modulo order $L$ for
$$
 R=Y-x^9,\qquad Q=(J_*+cH^6)/x^9 .
$$
The initial terms are
$$
 R=(c-d)H^4+O(L),\qquad Q=d H^8/x^9+O(L).
$$
For this and for the endpoint calculation below, let $V_G$ be slot one at G. In both cases the incoming odd spread is at least 3. The exact first odd formula at the zero gives $V_G=E^3-EP_0 H+O(9)$. At G the cubed first positive even root is $x^9+\beta x^{12}+O(27/2)$. After $c$ the first coordinate is $A=-cH^2+V_G$. Its positive even roots are $-cH^2+O(3e)$. Hence after $d$ the first coordinate is
$$
 Y=x^9+\beta x^{12}+(c-d)H^4+H^5-cdH^2 V_G+O(27/2)
$$
and $J_*=-cH^6+dH^8+O(9e)$. Here $9e\ge9+L$. For $c=d$ the difference $H^5-H^2V_G$ equals $H^3 E P_0+O(9+2e)$ and has exact order $3+4e$.

For an additional pair $a,b$, use the operators
$$
 Z(f)=(H^6 x^9 f)^{1/3},\qquad U(f)=H^4 f/x^9 .
$$
They are $\mathbb F_3$-linear. In the new rooted units the update modulo $O(L)$ is
$$
\begin{split}
 S&=Q-a x^9+aR-aR^2/x^9,\\
 R'&=R-bH^4-bc\, Z(S),\\
 Q'&=S+bH^8/x^9-bc\, U Z(S).                                    \tag{8}
\end{split}
$$
Indeed the intermediate first term is $A=J_*-aY^2=-cH^6+x^9 S$. Before undoing the cube, the next first coordinate is $Y^3-b A^2+O(3L)$. The bound on the shifted even cube is $15e\ge3L$ by the I spreads. The first sign scalar in slot one costs at least 36. For slot one of the pair the expression is $A^3+bA^4+O(3(9+L))$. The I spread gives the shifted odd error order at least $9e$ in $x$ units, so its cube costs at least $27e$. The slot-two scalar correction before that cube has order at least 30. The intermediate positive even carry has order at least 27. Remaining second-sign scalar terms start at $30e$ or higher and the last carry costs at least 81. Keeping the linear cross term in $A^4$ gives precisely the last term of (8). In particular that term cannot simply be dropped in the $7/3$ case. All operations respect the cutoff since $Z$ divides the deficit below $L$ by three and $U$ increases order.

### A nonzero coefficient for any number of further pairs

The following verification concerns actual monomials modulo $O(L)$. Let
$$
 A_0=x^9,\quad B_0=H^4,\quad C_0=H^8/x^9 .
$$
For $e=5/2$, $L=12$, and $C_0=\zeta Z(A_0)+O(L)$ because $H^6/x^{15}=\zeta+O(3/2)$. Orders in the $Z$-chains on $A_0,B_0$ have deficits $3/3^i,2/3^i$ below $L$. Apart from its $B_0$ term, $R$ has order at least 11. Its square divided by $x^9$ contributes only a multiple of $C_0$ below $L$. The term $UZ(S)$ is already at the cutoff.

For $e=7/3$ express deficits in sixths of a unit below $L=23/2$. The three starting deficits are $15,13,11$. Again the only unshifted term in $R$ is a multiple of $B_0$. The other terms have deficit at most 5, since they are shifted by $Z$. In $R^2/x^9$ the square of this remaining part is already beyond the cutoff. The other contributions are a multiple of $C_0$ and $U$ applied to the remaining part. The same extra operator occurs in $UZ(S)$. It subtracts 2 from the deficit, so it only retains the three first shifts, of deficits $5,13/3,11/3$. Their images have deficits $3,7/3,5/3$. Applying $Z$ again gives deficit at most 1, and another $U$ after that gives nothing. This lists all possible chains. The only coincidence up to shifts is $UZ(C_0)$ with $Z^2(A_0)$. Their ratio is $H^6/x^{14}=1+O(1/3)$ and the deficit is just $5/18$, so they agree at the retained precision. In particular the $B_0$ chain is disjoint from all others.

In either case distinct remaining orders force a common first nonzero reading if any $B_0$ coefficient is nonzero. Write $P,T$ for the $B_0$ coefficients in $R,Q$, respectively, as polynomials in a shift $z$ denoting $Z$. By (8) they start at $(c-d,0)$ and update by
$$
 T'=T+aP,\qquad P'=P-b-bc z T'.
$$
Once $P$ has degree higher than $T$, its degree increases by one per pair. When $c=d$ the first further pair gives $(-b,0)$. Consequently, except when $n=0,c=d$, $9<\operatorname{ord}R<L$ and this order is common. The corrections in $J_*^3$ and $J_*^9$ to their indicated reference powers start at relative gaps at least $9/2$ and 3 respectively, strictly after $\operatorname{ord}R-9$. This proves (7) in these cases.

When $n=0,c=d$ and $e=5/2$, $R\sim \beta x^{12}$ gives gap 3. For $e=7/3$ the gap 3 in $Y^{14}$ may cancel against the term in $E^{54}$ coming from $D$. The next term in $Y$ has order $37/3$ as calculated above. Its relative gap $10/3$ in $Y^{14}$ is strictly before the next possible gap 4 in $E^{54}$, and replacing $E^{54}$ by $H^{54}$ costs gap at least 18. Thus the common reading is either 3 or $10/3$, proving (7) also in the exception.

### How (7) is used after a zero

Append $0s$ to this I state. Use $Y$ units now. By the I exit calculation with $q=6e/9$, the new first coordinate and discrepancy are
$$
 A=-s Y^2+O(1+q),\qquad T_*=J_*^3+O(\min(6,2+h)),\qquad
 h=\min(3p,2+q,3q).
$$
Undoing previous common cubes does not change any ratios. When $e=7/3$, (7) gives
$$
 \operatorname{ord}_A\big(T_*-cs A^{7/3}\big)=7/3+\sigma,\quad
 0<\sigma\le (10/3)/54 <1/9.
$$
Indeed the relative error in $A$ costs at least $q-1=5/9$ in $Y$ units and the cubed error in $T_*$ is later too. This justifies the residue flag.

When $e=5/2$ put $u=-c\zeta$. Then $T_*=\theta Y^5+O(6)$ with $\theta=J_*^3/Y^5$, and $0<\operatorname{ord}_Y(\theta-u)\le1/3$. The short test needed when $u=-1$ is as follows. Write $A=-sY^2+O(8/3)$ and take the pair $a=b=-s$. In $Y$ units, the entering $K-A^3$ has order at least 10 and $U_2-U_1=Y^3+O(10/3)$ from the two scalar endpoints. The odd spread is at least 6. Hence (2) gives
$$
 X'=-sY^6+O(8),\quad
 E'=T_*^3+Y^{10}T_*+O(15+2/3),\quad
 K'-(X')^3=Y^{27}+O(30).
$$
Substitution in (4) yields $F'=Y^{39}(\theta^3+\theta-1)+O(39+2/3)$. At $u=-1$ the constant cancels, leaving exactly the relative gap $\operatorname{ord}_Y(\theta+1)$. Thus the new return has $\kappa=(39+\operatorname{ord}_Y(\theta+1))/12$ in raised. The same final calculation applies from the close entry of the short tests with $0<\operatorname{ord}_Y(\theta+1)<1/2$. In the latter case take $Y$ to be the pre-sign first coordinate and $T_*=\theta Y^5$.

For instance the extensions 110210122011 and 110220122011 have $Y$ of order 18 in initial units. The gaps $1/9$ and $1/3$ give formal terminal orders 704 and 708. They can reach the same omitted old edge with different multipliers.
