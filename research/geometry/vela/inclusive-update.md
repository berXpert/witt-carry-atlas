# A short reduction of the inclusive pair update

Research follow-up A01, 23 December 2026. Reviewed base: `2b601637aff5cd1a9058403ebe41d9eea2968848`. Independent derivation by an AI researcher, coordinated by Vela. This is a proof reduction of the previously proposed [raw update (A)](../astra/vanishing-endpoints/arithmetic.md#raw-update-and-its-precision), not a new Lean result or a replay of the large endpoint.

Use the [local ghosts](../astra/two-run-excess/README.md#1-local-ghosts). Let $j\ge3$, $r=3^{j-1}$, $X=O_j=u_{2j}$, $Y=E_j=u_{2j+1}$ for arbitrary pairs $(1,x_i)$, $x_i=\pm1$. Write $\mu_i\in\{-1,0,1\}$ for the signed representative of $1-\sum_{k\le i}x_k$. The [run law](../../../lean/WittCarryAtlas/Ternary/RunLaw.lean) supplies
$$
 O_i=-t^{2\cdot3^{i-1}}+\text{later terms},\qquad
 E_i=\mu_i t^{4\cdot3^{i-1}}+\text{later terms}.
$$
The raw identities at inclusive cutoffs are
$$
\begin{aligned}
X'&\equiv X^3+x_jX^4-Y^2+X^5+C_jt^{12r}\pmod{t^{12r+1}},\\
Y'&\equiv Y^3+Y^4-x_{j+1}(X')^2-t^{18r}\pmod{t^{18r+1}},\\
C_j&=\mu_{j-2}+(\mu_{j-1}-\mu_j-x_j)/3 .
\end{aligned}
$$
The division is exact in the integers before reduction modulo three.

## Which old rows can meet the endpoint?

Subtract the local ghost equation for $u_n(t^3)$ from the equation for $u_{n+2}(t)$. With the lift convention in (1) of the [local ghost note](../astra/two-run-excess/README.md#1-local-ghosts), the direct difference is $\Delta_{n-1}(0,t)-\Delta_{n-1}(1,t)$; the old rows enter as $-\sum_{i<n}\Delta_{n-1-i}(b_i,u_i)$ and the new rows as $-D_1(b_n,u_n)-D_0(b_{n+1},u_{n+1})$. Signed lift stability permits replacing $u(t^3)$ by the cube in the lower comparison. Work coefficientwise modulo $3\mathbb Z_{(3)}$ until divided terms cancel.

From the [sharp scalar tripling table](../../../exploration/tripling.md) and its [Lean source](../../../lean/WittCarryAtlas/Ternary/ScalarTripling.lean), the first discrepancies satisfy $L_{2s}\ge9\cdot3^s$ with equality only for $s=0,1$, $L_{2s+1}\ge21\cdot3^s$, and $L_{2j-2}\ge21r$ for $j\ge3$. These inequalities follow by checking the initial entries and using $L_{k+6}=81L_k$ versus scale multiplication by 27. The $\Delta_0$ and $\Delta_2$ leading coefficients are $-1/3$ and $-1$ for either unit sign.

**Odd output.** For $n=2j$, older odd rows cost at least $14r$. Older even rows cost at least $12r$, with only $E_{j-1}$ and $E_{j-2}$ able to reach the closed endpoint. The initial $u_1$ and direct unit terms cost at least $21r$; the direct zero term starts at $3^{2j}>12r$. The two old terms contribute $+\mu_{j-1}/3+\mu_{j-2}$ at $12r$. The new terms reduce to $x_jX^4+X^5-Y^2$, together with $-28x_j/3-\mu_j/3$ at that degree. Their sum is $C_j$ modulo three because $28\equiv1\pmod9$.

**Even output.** For $n=2j+1$, the older even rows cost at least $28r$, $u_1$ at least $21r$, direct unit at least $27r$, and the direct zero term is later. The only old odd rows at $18r$ are $O_j$ with $\Delta_0$ and $O_{j-1}$ with $\Delta_2$, contributing $-1/3$ and $-1$. The new terms give $Y^4-x_{j+1}(X')^2-(X')^3/3$. The divided cube contributes $+1/3$ since $X'$ has signed leading term $-t^{6r}$; hence the fractions cancel and the residual is $-1$. This is the older odd-row correction present in (A).

## Remaining proof obligation

The scalar table and signed run law are formal dependencies. The assembly here still needs a formal lemma for the subtracted local ghost equation with lift-stable substitution and endpoint precision, including the finite $D_1$ divided coefficient. The derivation leaves the **G5 transport budget** independent: verify the strict and closed windows for interleaved single/double steps without assuming the proposed second term or endpoint rule. The proof reduction does not establish that transport and does not upgrade G5 extension's status. No larger numerical example or Lean build was run for this follow-up.
