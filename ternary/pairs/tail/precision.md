## Exact rows and bounds on zero gaps

Use the notation $U_i,F_r,D_r$ of proof/run-law.md. The reverse comparison is through degree $K=729$ with $S=729$, modulo $3S=2187$. After coordinates before index $n$ have been consumed define
$$
R_j=S\left(t^{3^{n+j}}/3^{n+j}-\sum_{i<n}F_{n+j-i}(X_i,U_i)\right).
$$
Store $a_0=R_0$ and $a_j=R_j-R_{j-1}$ for $1\le j<13$. Set $a_{13}=0$. The factor $S$ clears all surviving denominators since the coefficient of degree $k$ in the normalized binomial is a signed integer divided by $k$, and $v_3(k)\le6$. At levels $r\ge13$ the factors $1-3^r/i$ for $i\le729$ are 1 modulo $3^7$ in the product formula, so normalized scaled coefficients stabilize. Pure powers at these levels exceed the cutoff. This proves the zero row convention.

The next response is $U=a_0/S\bmod 3$. Reading digit $b$ updates
$$
a'_j=a_{j+1}-f_{b,j}(U),\qquad
f_{b,0}=S(F_1(b,U)-U),\quad f_{b,j}=S D_j(b,U)\quad(j>0).
$$
Start with $f_{0,j}(t)-f_{1,j}(t)$. This is refine.cpp. The direct stages in rows.hpp and short.hpp use K=540 and K=288 respectively with S=243, L=11 and modulus 729. The same argument applies since degrees below 729 have 3-adic valuation at most 5, so levels from 11 onwards stabilize modulo 729. Lift changes by multiples of 3 vanish in these scaled expressions modulo $3S$.

Write $T(Z)=(SZ,P_1(Z),P_2(Z),\ldots)$ with $P_j(Z)=SZ^{3^j}/3^j$, ignoring powers past the cutoff. Digit 0 fixes this state. Set $E_j=a_j-P_j(U)$ for positive rows. Then
$$
U'=U+E_1/S\pmod3,\qquad E'_j=E_{j+1}+P_j(U)-P_j(U').
$$
If the completed prefix has weight $P$ and last run length $l$, initial degree bounds for $E_j$ are
$$
e_j=P H(l+j)/H(l).
$$
This follows by extending the suffix comparison of proof/run-law.md by $j$ positions. A unit at the start of that run has this cost. A split can only increase the cost, as can including a preceding gap. An older zero with $r$ positions after it costs $3^{r+j}$ times its input weight, which also suffices by $3^{r+j}\ge H(r+j)$. Pure terms and $P_j(U)$ respect the bound. Before any interior digit take $l=0,P=1$, giving a conservative root estimate.

For each further zero use the simultaneous update
$$
e'_j=\min(e_{j+1},e_1+(3^j-1)P).
$$
The power difference has this lower bound by choosing lifts of $U,U'$ equal below $e_1$. Both have order at least $P$. The starting bounds are nondecreasing under this update and the map is monotone, so a threshold once passed covers every longer gap.

In particular $e_2\ge3W$ and $e_1\ge3W/2$ at the end of the weight-192 family. After two trailing zeros the errors are above 729 since the second update gives at least 4.5W. At the direct cutoff 540 even one such zero suffices. For leading zeros the initial bounds $H(j)\ge2j$ give $e_j\ge2j+2r$ after $r$ steps. Thus 364 leading zeros suffice at cutoff 729. The first row always has order one before the first nonzero interior digit.

## How the finite calculation certifies longer gaps

The main idea is to compare a suffix after a zero gap to the same suffix starting at the stationary state $T(U)$. If its output in a formal argument $Z$ has order $h$, the substituted output has order $h\operatorname{ord}(U)$ up to truncation. To do the comparison, compute the stationary trajectory with $Z=t^P$. This records $Ph$ or overflow. Substitution of any series of order at least $P$ in place of $t^P$ preserves the lower bounds. Substitution commutes with the transition by lift invariance.

For expand.cpp and runfast.cpp the preceding scale is exact (2 after the first unit or 1 before it). Every reference output has a first term within the direct cutoff of 540. Preserve the output through this term. The separate reverse calculation, described in comparison.md, allows general prefixes.

For each suffix propagate required degrees $q_j$ backward. Agreement through degree $q_j$ means any error starts strictly higher. From the transition, the previous row $j+1$ must agree through $q_j$. Let $d$ be the reference order of the old first row, a lower bound after substitution. Start the first-row requirement at $d$ capped at the current cutoff. In each polynomial with coefficient $c_k$ of $z^k$, changing the argument by a series of order greater than $p$ gives terms
$$
c_k\binom{k}{i}U^{k-i}\Delta^i.
$$
For each $i\ge1$ only the least $k$ with nonzero scalar modulo the working modulus matters. Raise $p$ until $(k-i)d+i(p+1)>q_j$. This is require in rows.hpp. Since $p\ge d$ for a nonzero truncation, a term with $kd>q_j$ never constrains this step.

When the original parameter has exact order $P$ and the comparison response has degree $d=Ph$ with $3\nmid h$, there is an additional precision reduction. Let $c_j$ be the substituted degree of row $j>0$ and $e=\max(0,\max_{j>0}(q_j-c_j))$ using the previous-row requirements. It suffices to keep the first row through $d+e$ if this is smaller. Indeed the response as a function of $Z$ has leading power $h$. A parameter change starting above degree $P+e$ can match all higher first-row coefficients successively, since the leading derivative is nonzero. A positive row of degree $c_j$ then changes only above $c_j+e$. This argument applies at each step to any comparison parameter of exact order $P$, and skips an overflow first row. Capping a positive-row degree at one above the cutoff is conservative.

