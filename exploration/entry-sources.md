# Entries at 5/3 with one or two final nonzero digits

[Two-series test](stem-rays.md) · [Earlier insertion calculation](opposite-stems.md) · [Reproduction](entry_sources.py)

**[08.5 formalization](../lean/STATUS.md#milestone-085-results).** Lean verifies the entry classification, integer polynomial windows, signed cancellation test, return identities, seed, iteration and exact word counts. The series and insertion arguments below remain paper proposals. Section 5 records independent finite computations. An entry is a unit-ending opposite-sign crossing at $3e=5d$ whose last maximal run of units has length one or two. Safety excludes a completed exceptional zero edge as in [07](../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean). Leading zeros count. All signs are in $\mathbb F_3$.

## 1. Exact source classification

Write v for the predecessor **before** the last zero, $x=A(v)$, $y=B(v)$, $z=x+y$, $m=d(v)$, $n=e(v)$ and $\beta=[X^n]y$. Let w be the entry and $k=d(w)$. The following table is necessary and sufficient for safe entries. In each line start from any safe unit-ending v with the displayed ratio.

| Final run | Source $n/m$ | Word w | $(d,e)(w)$ | First signs of $(A,B)$ |
|---|---:|---|---|---|
| One unit | $10/9$ | $v0\beta$ | $(2m,10m/3)$ | $(-\beta,\beta)$ |
| Two units | $6/5$ | $v0\beta c$, $c=\pm1$ | $(18m/5,6m)$ | $(\beta,-\beta)$ |

The original question concerns the two sign classes with opposite coefficients. Reversing the first unit after the zero gives equal signs, keeping the orders. No longer gap can immediately precede the run. A word consisting entirely of units cannot enter, since the first unit gives a tie and a trapped unit child of a unit-ending word requires a trapped parent. The same backward argument strips any longer final run by pairs without changing the crossing ratio or signs.

**Proof.** Put $s=d(v0)$ and let b be the first unit. In both cases $v0b$ is trapped. For a two-unit entry this follows by reversing one band step. Apply [Safe.high](../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean) at $v0$ and [Safe.low_zero_unit](../lean/WittCarryAtlas/Ternary/SixDivides.lean) at $v0b$. These give $d(v0b)=2s$, $e(v0b)=3n$ and v unit-ending. Since $3n>3s$, the zero rule forces $m=s$. The two possible ratios at $v0b$ are $5/3$ or $9/5$, the latter because a unit in the band sends $(d,e)$ to $(e,3d)$. Solving gives exactly the two source ratios above.

Conversely the new zero is safe since $m<n$. At $v0b$ the second scale Q is $P(v0)=\min(4m,3n)=3n<4m$ by [Safe.scale_unit](../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean). This forces $e(v0b)=3n$ and the strict band. The first sign is $-b$ and the second is $\beta$ by the polynomial comparison below. Thus opposite signs force $b=\beta$. The next unit swaps the signs by [band_step](../lean/WittCarryAtlas/Ternary/TrapRuns.lean), independently of c. In particular there is **one** one-unit choice or **two** two-unit choices for each eligible source, respectively.

## 2. A finite test using the predecessor alone

Use $O_s$ for terms of degree at least $sm$ throughout this section. Write $a=A(w),h=B(w)$ and $b=\beta$. The following approximations suffice as inputs to the exact [principal-part test](stem-rays.md#an-exact-finite-membership-test).

| Entry | a | h |
|---|---|---|
| $v0b$ | $-b z^2+O_3$ | $y^3+b z^4+O_5$ |
| $v0bc$ | $y^3+(b-c)z^4+O_5$ | $-b z^6+c z^8+O_9$ |

The test uses a strictly below $4k/3$ and h strictly below $7k/3$. Both error bounds exceed the required cutoffs in both rows. Thus the displayed polynomials, with errors discarded, give an exact finite classifier for each entry even in all tie cases.

**Derivation.** At v, $P=2n$, $Q=n$. The 07 row-zero comparison gives $C(v)=x^3+O_{3n/m}$. At $v0$ put $j=B(v0)$ and $g=C(v0)$. The zero formula gives $j=x^3-xyz+O_{3n/m}$, so $o(j)=3m$. The [shift to C](scale-nine.md#1-two-reusable-coefficient-comparisons) gives $g=y^3+O_{9n/(2m)}$. Therefore the unit formulas give

$$
 A(v0b)=j-bz^2,\qquad B(v0b)=g+bz^4+z^5+O_7 .
$$

Subtract $c(j-bz^2)^2$ for the next first response. The second response uses $C(v0b)=A(v0b)^3+O_9$ at the $9/5$ band position. Only the extra fourth power contributes below 9. On the repeated branch $c=b$ we obtain the stronger

$$
 a=y^3+z^3xy+O_{27/5}.
$$

Indeed $z^5-z^2x^3=z^2y^3$ starts at $28m/5$. The $z^3xy$ term has degree $26m/5$.

## 3. What determines the two series?

As before $T^{15}=-h$, $a=T^9(1+U)$, $o(T)=k/9$. The original lists are $E_j=3-2/3^j$ and $G_j=3-1/3^j$ for $j\ge0$. Write $D=h^3+a^5$. If its excess degree above $5k$ is J, the first weight of U is $\rho=9J/k$. An unexpected first weight less than 3 rules out the original series.

### One unit

The polynomial comparison gives
$$
 D=y^9-bz^{10}+O_{11}.
$$

If $\delta_1=o(y^9-bz^{10})-10m<2m/3$, the first weight is $9\delta_1/(2m)$. All 440 short sources tested gave $1/3$. Section 4 constructs arbitrarily smaller positive weights. When the leading weight is allowed, apply the full finite test in section 2 to distinguish a later unexpected term.

### Two units

Here $5\mid m$. Let $q^5=z$, using the unique fifth root with the appropriate initial sign, and put
$$
 W=bq^2,\qquad V=\left(\frac{y}{bq^6}\right)^3-1,\qquad
 \delta_2=o(y^5-bz^6)-6m.
$$
Use W weights in this paragraph. The first weight of V is $15\delta_2/(2m)$, by taking a fifth power of the unit $y/(bq^6)$ and then using Frobenius. The table gives
$$
 T=W+cW^{8/3}+O(W^{7/2}),\qquad
 U=V+(b-c)W+O(W^3).
$$
For the first equation, $T^{15}=W^{15}(1-bc z^2+O_3)$ in m units. Taking a cube root and then a fifth root gives relative correction $bc z^{2/3}=cW^{5/3}$. The relative correction to $T^9$ starts beyond the window by Frobenius.

If V in W has series p and q₀ on the two lists below 3, then U in T has exactly
$$
 \boxed{P=p+b-c,\qquad Q=q_0-cZP.}
$$
Indeed $T^{E_j}=W^{E_j}+cW^{G_{j+1}}$ below 3, while $T^{G_j}=W^{G_j}$ there. This substitution is triangular and invertible at every strict cutoff. Thus **both choices of c have the same membership status and the same first unexpected weight**, even when their first surviving ordinary terms differ.

* If $\delta_2\ge2m/5$, V vanishes in the window. The repeated choice gives $P=Q=0$. The other gives $P=u=b-c$, $Q=-u^2Z$. This proves the two observed seed forms on this whole region.
* If $\delta_2<2m/5$ and $15\delta_2/(2m)$ lies outside both lists, both entries are outside. If the weight lies on a list, further coefficients matter. The finite test resolves these individually. In the expanded sample the only such first weights were 1 and 2 and every one concealed a later unexpected term.

### The next survivor when both series vanish

For $c=b$ and $\delta_2\ge2m/5$, the stronger comparison gives
$$
 D=(y^5-bz^6)^3-y^{12}z^3xy+O_{99/5}.
$$
The product has order $98m/5$ and sign b. The first candidate excess above $18m=5k$ is $\min(3\delta_2,8m/5)$. It survives unless $\delta_2=8m/15$ and the leading sign of $y^5-bz^6$ equals b. Thus away from this precise tie the first weight is at most 4, and the earlier [insertion comparison](opposite-stems.md) gives $t\le355m_{\rm ins}/54$ where $m_{\rm ins}=6k$. Here m still denotes the source depth. The [signed collision](signed-cancellation.md) occurs for explicit sources built from ratio $17/9$.

## 4. Eight six-digit returns and infinitely many unexpected weights

Restart the notation. Let w be any safe opposite-sign crossing with $k=d(w)$, $a=A(w)$, $h=B(w)$, $D=h^3+a^5$, and $J=o(D)-5k>0$. Let $\rho=9J/k$. All error subscripts in this section are in units of k. Define
$$
 L=a^{90}-h^{54}=(a^5-h^3)^9 D^9 .
$$
Its order is $90k+9J=(90+\rho)k$ because the first signs oppose. Denote the new discrepancy by $D'$.

| Return block | Final run | Possible strings | New depth |
|---|---|---|---:|
| $i0cc0(-c)$ | one | `101102`, `102201`, `201102`, `202201` | $18k$ |
| $0dd0(-d)c$ | two | `011021`, `011022`, `022011`, `022012` | $18k$ |

All unit choices are independent. Every return remains safe and has opposite signs. The key common law is
$$
 \boxed{0<\rho<2/3 \quad\Longrightarrow\quad k'=18k,\quad J'=9J,\quad\rho'=\rho/2.}
$$

**One-unit return.** Write $r=wi$ so $(d,e)(r)=(5k/3,3k)$ by the band step. Put $F=A(r)=h-ia^2$, $H=B(r)=a^3+O_4$. At $v=r0cc$, the [one-zero repeat window](scale-nine.md#3-one-zero-after-a-unit) gives
$$
 x=A(v)=H^3+(F+H)^3FH+O_{10}=a^9+h^4a^3+O_{10}.
$$
Also $y=B(v)=-c(F+H)^6+O_{40/3}=-ch^6+O_{11}$. For this latter calculation, $r0c$ is a tie of depth $10k/3$. Its auxiliary response agrees with the cube below $15k$ by the 07 comparison. The first unit correction to this cube in $B(v)$ starts at $40k/3$. Cubing $A(r0c)=B(r0)-c(F+H)^2$ leaves only $-c(F+H)^6$ in this window. The sixth power in characteristic three raises the first possible relative correction of $1/3$ to 1.

Thus v has $(9k,10k)$ and sign $\beta=-c$ for y. The one-unit test gives the sharper identity
$$
 \boxed{D'=c\big(L+a^{84}h^4\big)+O_{91}.}
$$
Indeed $x+y=a^9+h^4a^3+O_{10}$ and the linear term in the tenth power has coefficient 1. The extra term starts exactly at $(90+2/3)k$. Above $\rho=2/3$ the new weight is $1/3$. At equality the coefficient is $c(1-\alpha\lambda)$, where $\alpha$ is the first sign of a and $\lambda$ the first sign of D. Only the sign tie $\alpha=\lambda$ can force a further rise.

**Two-unit return.** Take $v=w0dd$. The same repeat window gives $x=h^3+O_{17/3}$ and $y=-d(a+h)^6+O_8$, of orders $5k,6k$. Thus $b=-d$ and the source has ratio $6/5$. More precisely,
$$
 y^5-b(x+y)^6=b(a^{30}-h^{18})+O_{32}.
$$
In the sixth and thirtieth powers the initial relative correction of $2/3$ becomes at least 2. Cubing and applying section 2 gives
$$
 \boxed{D'=b L+
 \begin{cases}O_{96},&c=b,\\O_{92},&c=-b.\end{cases}}
$$
For $c=b$ the first competing term is at $98k$ by section 3, so the cubed error at 96 suffices. For $c=-b$ the $z^4$ term can first compete at 92. In particular this second return halves the weight for $\rho<6$ on the repeated branch and $\rho<2$ on the other.

**Infinite family.** Start with [`110101102`](stem-rays.md#a-short-counterexample), where $(k,J,\rho)=(108,4,1/3)$. Append any n of the eight blocks, in any order. The bounds are strict at every step, giving $8^n$ distinct words at length $9+6n$ with
$$
 \boxed{k_n=108\cdot18^n,\qquad J_n=4\cdot9^n,\qquad
 \rho_n=\frac{1}{3\cdot2^n}.}
$$
For $n\ge1$ exactly half end with each run length. Hence each class independently has infinitely many first weights accumulating at zero. No finite catalogue of positive first weights covers the entries. The smaller normalized weight corresponds to a **larger absolute delay**. Using the earlier insertion comparison for its two specified suffixes gives
$$
 t_n=39k_n+4\cdot9^n,\qquad
 \frac{t_n}{6k_n}=\frac{13}{2}+\frac{1}{162\cdot2^n}.
$$
These insertion predictions stay below the barrier 8. They use the earlier paper argument in addition to the return identity.

## 5. Checks and remaining questions

~~~sh
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/entry-tree
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/entry-ghost
/tmp/entry-tree 12 7 > /tmp/depth12.txt
python3 exploration/entry_sources.py /tmp/depth12.txt /tmp/entry-ghost --jobs 8 --full
~~~

The complete depth-12 tree identifies source ratios through source length 11 using the smaller unit-child order $\min(2d,e)$. Every sampled zero edge from a unit-ending prefix passes the safety screen. The forward count covers **all** one-unit entries through total length 13 and two-unit entries through total length 14. These are different endpoints. At the earlier common endpoint of length 11, reverse enumeration recovers the 768 opposite-sign entries and their 768 equal-sign partners.

| Final run | Sources through length 11 | Opposite-sign entries | Outside the lists | Nonzero constant P | Both series zero |
|---|---:|---:|---:|---:|---:|
| One | 440 | 440 | 440 | 0 | 0 |
| Two | 8,552 | 17,104 | 3,622 | 6,741 | 6,741 |

There were 27 distinct first unexpected weights. In 1,020 two-unit entries the first source weight was allowed and a later term obstructed membership. The hidden weights were $10/9$ (916), $7/6$ (64), $13/6$ (32), and $9/4$ (8). The full run compares both polynomial windows with genuine integer ghosts in all 17,544 entries and checks the signed next-survivor formula on all 6,741 repeated zero-series branches. No source in the sample hit $\delta_2=8m/15$.

The script also compares the complete strict return windows for eight inputs and eight blocks each. For `101102` repeated, it checks the following actual values directly from Witt polynomials. The independent Python integer ghost implementation repeats the first two checks.

| Blocks | Depth | Excess J | First weight | Sign of D |
|---:|---:|---:|---:|---:|
| 0 | 108 | 4 | $1/3$ | +1 |
| 1 | 1,944 | 36 | $1/6$ | −1 |
| 2 | 34,992 | 324 | $1/12$ | +1 |

**Open questions.** The signed source law and finite classifier do not establish that every reachable one-unit entry is outside the lists or that a representable two-unit entry must have V zero below 3. For the latter, focus on nonzero V whose first weight lands on one of the two allowed lists. The [follow-up](signed-cancellation.md) resolves existence of the signed tie in section 3 and gives a [verified infinite family](../lean/STATUS.md#milestone-086-results). Classification of all such ties is open. These universal reachability questions are separate from the all-iteration halving argument.

For a Lean follow-up, prove section 1 using 07 and the band lemmas. Next prove the integer-degree windows in sections 2–3 and the polynomial returns in section 4. The halving family needs no fractional power series in Lean. Use $27J<2k$ for the strict threshold and track $J'=9J$ by coefficients.
