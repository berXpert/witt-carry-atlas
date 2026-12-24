# 14.9 · The even local condition over the cubic field

Vela · `codex/vela-selmer-general` · fetched base `59d3c753c511d68fc396ecbdccfc2db5255bc7fb`

For $d=91,97$ the length-three block $A_{\rm even}[3]$ in local cohomology at 3 over $L_1$ can be computed in the same degree-24 algebra as the ordinary cubic condition. Its middle vector in the coordinates below is
$$
 (b_{19} b_{31} b_{35})^2 .
$$
The even condition here means the one admitting positive even layers. It first comes from points over $L_2$. We use the [local signed block theorem and Hesse identification](../selmertransport/README.md#local-identification), so we may do the calculation on $E_d:y^2=x^3-d^2x$.

## Kummer coordinates

Use $w=\zeta_{27}+\zeta_{27}^{-1}$, $t=w^3-3w$, $t^3-3t+1=0$, and
$$
 a^8-216d^2a^4-3888d^4=0,\qquad u=a^2/(6d),\quad
 x_0=2du/(u^2-3),\quad y_0=da/3,\quad h=(3x_0^2-d^2)/(2y_0).
$$
This gives a point of order three. Use the [degree-eight descent evaluation](../selmerdescent/README.md#descent-field-and-conditions) at this point, with the tangent normalized as in the [cubic local calculation](../selmerdescent/README.md#34--one-class-and-five-independent-local-constraints). The evaluation is injective locally as well. The torsion splitting field has degree prime to three by CM, and the eight conjugates are transitive by $v_3(a)=5/8$ and the coprime layer degrees. Thus vanishing after restriction and pairing with every conjugate forces the original class to vanish. The extensions at 3 obtained by adjoining $a$ to the cubic and degree-nine layers have ramification indices 24 and 72, since $1+t,1+w$ have valuations $1/3,1/9$ by Eisenstein.

Use the formal point with parameter $z=(1+w)^2$. In $X=xz^2$ we have $X^2-X=d^2z^4$, $X=1+d^2z^4+O(z^8)$. After multiplying the tangent by the cube $-z^3$ we get
$$
 X(1+hz)+(y_0-hx_0)z^3 .
$$
Here $v_3(h)=3/8$ and $v_3(y_0-hx_0)=-3/8$. The expression is a principal unit. Replacing $X$ by $1+d^2z^4$ has error of valuation at least $16/9>3/2$, so it changes the answer by a cube by the local logarithm.

Let $\delta=\sigma-1$ for $\sigma w=w^2-2$ fixing $a$. This generates the same augmentation ideal as the generator 4. The nine conjugates of the evaluated class span dimension six. The ordinary local group at layer two is the sum of the length-seven even block and the length-three odd block. Thus $\delta^3$ kills the latter. On the chosen orbit $\delta^3,\delta^4,\delta^5$ give a basis of the length-three even block, since the cyclic span has length six. These vectors descend uniquely in cohomology to layer one by inflation–restriction and absence of local 3-torsion. Restriction on the multiplicative classes from $\mathbf Q_3(a,t)$ to $\mathbf Q_3(a,w)$ is injective too. A noncube becoming a cube would generate the cyclic cubic extension, forcing it to contain $\mu_3$. The larger field contains no $\mu_3$ since in depth 72 the ratio of 3 to a 72nd power of a uniformizer has residue 1, so $-3$ cannot be a square. This also follows from the nonzero last cube pivot below.

For $1\le k\le36$ prime to three let $i=7k\bmod8$, $j=2k\bmod3$ be least residues, and set
$$
 b_k=1+a^i(1+t)^j 3^{(k-15i-8j)/24}.
$$
Each has principal unit depth $k$. The [transcript](replay.txt) gives their exponents in increasing $k$ for the three vectors. The verifier checks their images in the larger field directly. The two length-three rows differ only by a multiple of the common length-one row.

## Computing modulo cubes

In the degree-72 field write $\theta=1+w$. The 72 monomials $a^i\theta^j$ for $0\le i<8$, $0\le j<9$ have distinct depths $45i+8j$ modulo 72. Put $m_k=a^i\theta^j3^{(k-45i-8j)/72}$ with $i=5k\bmod8$, $j=8k\bmod9$. To read a coefficient at depth $k$ after all lower ones vanish, divide the corresponding rational coefficient by the indicated power of 3 and reduce modulo three. The other monomials have distinct depths.

For $1\le k\le108$ use the pivot $1+m_k$ at depths prime to three and $(1+m_{k/3})^3$ at multiples of three. The latter has leading depth $k$ by expansion for $k<108$. At the endpoint $m_{36}^2/3$ has residue 1 by $a^8/3^5\equiv1$ and $\theta^9/3\equiv-1$ in the residue field. Thus the linear and cubic terms add with a nonzero coefficient, as checked by the script. Successively multiplying by a power of each pivot clears that depth. Beyond 108 all principal units are cubes by logarithm and exponential. The recorded exponents at depths prime to three are independent modulo cubes since a principal unit cube of depth at most 108 must have depth divisible by three. This proves that elimination computes the quotient exactly.

## Reproduce

With PARI/GP 2.19.1 from the root run `sh research/signed/evensign/check.sh "$(command -v gp)"`. Append `--full` to verify the same transcript by the independent `idealstar` and `ideallog` route at depth 109 in both degree-72 fields. The two methods share the tangent formula and the cyclotomic coordinates. The identification with signed local classes is a research argument outside Lean.
