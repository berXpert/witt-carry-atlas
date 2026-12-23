# A parent construction that always exists

This gives a norm-compatibility criterion for $u=2$ without assuming even a single successful height lift beyond the first trit. It also recovers the true norm class from **two** successive parent constructions independently of the accuracy of their height predictions. It is an arithmetic argument outside Lean.

Keep [the signed identity](../strictnorm/README.md#a-vector-identity-at-every-level). Put $B=1360\cdot8q/(\lambda e(P))$, $s_n=(-1)^{n+1}$, $N=3^n$, $b_{n+1}=s_n B\bmod3N$. In $K_n$ the unit $M'=M_{n+1}$ has a unit top row. Compute only from the parent data
$$
 r_n=\operatorname{bal}_{N}\left(b_{n+1}+\frac{w_*(U_n)}{w_*(M')}\right),\qquad
 Y_n=\left(U_n(M')^{b_{n+1}-r_n}\right)^{1/N}.
$$
Here $\operatorname{bal}_m$ chooses the unique representative in $[-(m-1)/2,(m-1)/2]$. Retain the weights of $U_n$ modulo $3N$. Changing the lift of $b_{n+1}$ by $3N$ changes $Y_n$ by a cube.

**Existence independently of the proposed exponent.** The [projection and descent](../distribution/README.md) give
$$
 X_n^N\equiv U_n(M')^{j_{n+1}}\pmod{K_n^{\times 3N}},
$$
where $j_{n+1}$ is the actual matching exponent. In particular $r_n\equiv b_{n+1}-j_{n+1}\bmod N$. Thus $Y_n$ exists and is unique in $K_n$, even if the proposed exponent fails to match modulo $N$. This argument uses the existence of an actual exponent, without its numerical value or any height comparison.

**What the norm detects.** Write $x_n=[X_n]$ and $\mu=[M_1]$ using additive cube classes. The point $[3]T_2$ in the first Miller function lies in $K_0=D_0$. Hence $\mu$ is a constant class throughout the tower and is nonzero by the [Miller pivot](../witt/README.md#an-unconditional-pivot-for-the-point-function). Since $M_{n+1}=M_n^{-1}F_n^{3^n}$ we have $[M']=(-1)^n\mu$ in $K_n$. Taking the $N$th root in the preceding congruence gives
$$
 [Y_n]=x_n+\frac{b_{n+1}-j_{n+1}-r_n}{N}(-1)^n\mu.
$$
All these classes come from $D_n$. Their interpretation in $D_n$ is unambiguous on classes inverted by $\alpha$. To check injectivity for this part, work in $L_n$ over $\Phi D_n$. The character of a cube root under the principal norm-one scalars takes values in $\mu_3$ and is unchanged by $\alpha$, which is central and fixes $\mu_3$. Inversion of the class inverts the character. Therefore the character is trivial and the root descends to $\Phi D_n$. The quadratic norm gives descent to $D_n$. Both $\mu$ and $x_n$ are inverted by $\alpha$.

Consequently $(\gamma-1)[Y_n]=[W_n]$ holds for **any** predictions. Moreover
$$
 \mathrm N_{D_{n+1}/D_n}[Y_{n+1}]=x_n
$$
since the norm of the constant class is $3\mu=0$, and the [actual classes are compatible](tower.md#a-unique-norm-compatible-solution). The norm in this formula acts on the descended classes, not on arbitrary representatives in the larger $K$ fields.

Under the [height comparison](../strictnorm/README.md), put $z=(1-u/2)B$ and let $z_n$ be its balanced trit at $3^n$. Then $b_{n+1}-j_{n+1}\equiv s_n z\bmod3N$ and $r_n=s_n\operatorname{bal}_N(z)$. The signs cancel to give
$$
 \boxed{\quad [Y_n]=x_n-z_n\mu,\qquad
 \mathrm N_{D_{n+1}/D_n}[Y_{n+1}]-[Y_n]=z_n\mu.\quad}
$$
As $B$ is a unit and $z_0=0$ by the known first trit, the predicted classes are norm compatible for **every** $n\ge1$ if and only if $u=2$. The criterion uses no roots whose existence is equivalent to the desired height match. Its unresolved part is to prove the norm transitions from the rational recurrence and the Robert distribution.

Two limits matter. First, $Y_n$ is defined by its parent input, but checking its transition requires $Y_{n+1}$. Agreement at isolated indices does not control skipped trits. Second, a perturbation of $B$ by $3^k$ for $k\ge1$ changes $[Y_k]$ by $-\mu$ and leaves all earlier classes unchanged. The difference equation alone cannot rule this out. For the three computed parents $r_n=0$, so the [height predictions](../strictnorm/README.md#parent-field-tests) already compute these $[Y_n]$. The first two transitions are checked in the [tower replay](replay.txt) on their matching vectors.
