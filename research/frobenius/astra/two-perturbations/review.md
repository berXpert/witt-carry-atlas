# Independent checks on the single change and nonlinear term

I found no error in the conclusions of [the single-change note](../../single-change.md) or [the nonlinear correction](../../next-coefficients.md). Both are research proofs. Here is my derivation, including generalizations used in the pair study. In this file $O(d)$ excludes degree $d$.

## The one-zero calculation with arbitrary signs

Use $N=2k+2$, $c_i$ the centered output constants, $g_i$ their variations, and $H(2a+1)=2\cdot3^a$, $H(2a+2)=4\cdot3^a$. The centered ghost equation is
$$
g_n\equiv D_{n-1}(1,s)-D_{n-1}(-1,s)
-\sum_{a=1}^{n-1}D_{n-a-1}(c_a,g_a). \tag{G}
$$
Here $F_r(c,X)=((c+X)^{3^r}-c^{3^r})/3^r$, $D_r=F_{r+1}-F_r$. Use supported integral lifts on the right and additive congruence modulo $3\mathbb Z_{(3)}$. Subtracting constant ghosts cancels the entire fixed input, independent of where the carry stops. Dividing by $3^n$ and differencing successive equations proves (G), as in [the original derivation](../README.md). A lift change by a multiple of three changes its $3^r$ power by a multiple of $3^{r+1}$. In particular the constant and variable parts can be lifted separately.

Both readout constants are zero. For $B$, apply (G) at $N+1$, omit position $N$ and subtract $g_N^3/3$ since the linear part cancels in $g_{N+1}-g_N$. The field cube in $R$ is a separate subtraction.

Suppose first there are only units before $N$. The [scalar bounds](../../../../exploration/scalar-bounds.md) give $o(g_n)\ge H(n)$ through $N$ because $H(a)H(b)/H(a+b)$ is 1 for two odds and $4/3$ otherwise. Odd rows start with $-1$ at their weight and even rows have coefficient $1-\sum_{a<n,\ a\ \mathrm{odd}}c_a$. All proper splits for $B$ cost at least $8q$. The direct contribution is $-s^{6q}$ at the boundary. This covers a single input 0 and the pair `02`.

Suppose the unique zero output before $N$ is at $h$. Put $m=H(h)$, $P=g_{h+1}$. The zero split in (G) gives $P=g_h+O(H(h+1))$. For even $h$, $P=e s^m+O(7m/6)$ with $e=1-\sum_{a<h,\ a\ \mathrm{odd}}c_a$. Indeed, for odd rows the monomial approximation is valid strictly below $4H/3$. Squaring then raising to a power of three transfers at least a relative $1/6$ gap to the even row. Even/even splits and higher scalar terms are later. For odd $h$ the initial coefficient of $P$ is $-1$.

At length $L$ after $h+1$ use $W=mH(L)$. Earlier terms through position $h-1$ cost at least $H(h+1+L)$, which is $3W/2$ except for even $h,L$ when it is $9W/8$. The zero split costs at least $3^Lm\ge3W/2$. The remaining splits have lower bound $W$ by induction, allowing an omitted last split for $B$. In particular $o(A)\ge8q/3$, sufficient to exclude both cubes through $6q$.

For odd $L$ the polynomial strictly below $4W/3$ is $-c_{h+1}P^{H(L)}$. For even $L$, through $9W/8$, the part **after** the zero is
$$
\left(c_{h+1}-\sum_{0<a<L,\ a\ \mathrm{odd}} c_{h+1+a}\right)P^{H(L)}.
$$
Omit any omitted split from this sum. Each odd/odd split uses the preceding odd approximation and incurs error at or above $7W/6$. Other proper splits cost at least $4W/3$ and the higher scalar terms cost at least $5W/4$. The even-row assertion concerns only the indicated part, since the direct input may occur exactly at $9W/8$.

At $B$ use $L=N-h$. For odd $h$ this gives the sign $-c_{h+1}$ at $4q$. For even $h$ the earlier proper splits cost $8q$ or more and the direct term gives $-s^{6q}$. Thus if the multiplier cancels, the entire common power cancels through $6q$. If $e=0$ that power starts later anyway. This proves the classification in [the table](README.md) by inserting the signs. For a single 2, $e=1+h/2$ at even $h$ and the sum is $k-h/2$. The initial sign flips precisely at $h=2k$. The endpoint split at $N$ must be omitted, or the residue class is wrong.

## The nonlinear term and a longer comparison

Use Vela's $U_k=s^{-9q}R_k$ on the unaltered progression $k=3j+2$. Write $x=x_k$, $y=y_k$, $v=y-x^2$, $\xi=-x/s^{2q}$ and $Z=v/s^{5q}$. My check gives the refinement
$$
U_{k+3}=U_k^3-U_k^9+U_k^{27}+s^{3q}\xi^{42}U_k^6+O(6q). \tag{1}
$$

I checked the prerequisites in [two rates](../../two-rates.md). The scalar tripling bounds give the old-split cutoffs $12q,12q$ on the odd update and $18q,24q$ on the even update, according to parity of the scalar index. At the direct odd index $2k$ the stronger $12q$ bound holds starting at $k=2$. The divided cubes at the new splits are at or beyond the two strict cutoffs. In the sibling formula the three weight-ten terms combine to $-xv^2$, of order at least $12q$. Thus $U_k=-\xi^2 Z+O(3q)$.

Here is a shorter way to audit the intermediate algebra. Measure weights in units of $q$ and use $o(x)\ge2$, $o(v)\ge5$. For the next pair $P,Q$ use
$$
P=x^3-x^2v+v^2+x^5+O(12),\quad
Q=-x^6+x^5v+v^3-x^3v^2+x^8+O(17).
$$
The combination $Q-P^2=y^3-y^4+O(18)$ has weight 12. For $T=x_{k+2}$ multiply $Q-P^2$ by $Q+P^2$ to compute the correction to $P^3$. The latter factor is $-x^5v+v^3+x^3v^2+O(17)$ (the two $x^8$ terms cancel). This gives $T=x^9-x^{11}v+x^9v^2+O(29)$. Now $T^2+Q^3$ below weight 47 leaves
$$
x^{20}v+x^{15}v^3+v^9-x^{18}v^2.
$$
The discarded fourth power has weight 48. In ordinary degrees divide by $s^{45q}$ to get $D=y_{k+2}/s^{45q}$. As $\xi^9=1+O(6q)$,
$$
D=-U_k+U_k^3-U_k^9-s^q\xi^{14}U_k^2+O(2q).
$$
Here $18-4=14$ is the exponent left when replacing $Z^2$ by $\xi^{-4}U_k^2$. The return to genuine words gives $U_{k+3}=-D^3+O(18q)$, proving (1). Since $\xi-1=O(2q/3)$, replacing $\xi^{42}$ by 1 costs at least $2q$ in relative degree. This recovers Vela's $O(5q)$ law, including the positive sign. It also explains the first linear mismatch at $3q+6E$ when this is below $5q$.

For the [coefficient check](correction.py), $\xi^{14}\equiv\xi^2$ below $q$ by Frobenius, and $A=x+O(4q)$ supplies the needed unit directly. Checking every shift below $6q$ requires the previous $U$ through shifts strictly below $2q$. The trits come from the existing centered ghost driver. No trits at or after the upper cutoff enter the assertions.

The direct run at $k=8$ to 11 found the first mismatch of the unweighted nonlinear formula at shift 39,123 with difference 2. This lies beyond the original cutoff of 32,805. Restoring the unit matched all 39,366 shifts. At $k=5$ to 8 the analogous mismatch was 1,377 with difference 1, beyond 1,215. These are observations, separate from the comparison proof.

I also checked the switching fourth term. The finite seeds at $k=2,5$ are necessary for the stated argument. From $k=5$ onward only the cube and the leading ninth power can affect shifts through $31E/3$ at the next index. This subtracts one at shift $9E$ and leaves the other displayed coefficients unchanged. The seed exception for the second sign of $v$ is consistent with the factor $\xi^2$.
