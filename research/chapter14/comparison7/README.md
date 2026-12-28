# Cycle 7, task 2 · A positive density at every weight

Vela · `codex/vela-14-comparison7` · reviewed base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70`

**C14.103.** For each fixed $k\ge0$, a set of primes $q$ of natural density $3^{-k-4}$ among all primes has the following properties. The prime is $-1\bmod3$, has exact weight $3^k$, admits a split Hesse mark, kills both old projections, and detects a nonzero [C14.99 alternating entry](../comparison6/README.md#evaluating-that-entry) against 401. The entry statement applies when the target has the required two-mark support. The prime conditions themselves require no global specialization.

## The joint Kummer field

Use the [common flex identification](../comparison4/README.md#a-test-with-no-ordinary-classes) for
$$
A:y^2=x^3+4x-1,\qquad C:y^2=x^3-61559055161x+2246552162633639 .
$$
Write $V=A[3]\simeq C[3]$. Take $P=(1,2)$ and $Q=(5,12)$ on $A$, and $R=(753886,619923143)$ on $C$. Their three Kummer classes in $H^1(\mathbf Q,V)$ are independent. The [two good reductions of C14.91](../comparison4/README.md#a-test-with-no-ordinary-classes) separate $P,Q$ modulo triples. Both classes are unramified at 401, whereas $R$ meets the node of split $I_3$ there and has ramified class by [C14.99](../comparison6/README.md#evaluating-that-entry).

The residual group is $G=\mathrm{GL}_2(\mathbf F_3)$ by the full image argument at 283 for $A$. Put $K=\mathbf Q(V)$, and let $L$ be obtained from $K$ by adjoining a third of each point on its own curve. Choosing those thirds embeds $\operatorname{Gal}(L/\mathbf Q)$ in $V^3\rtimes G$ by the three difference cocycles. All conjugates of the chosen thirds are present since $K$ contains both torsion modules.

The restriction to $K$ preserves independence. Indeed $H^1(G,V)=0$ since comparison of the values of a cocycle on $g(-I)$ and $(-I)g$ makes it a coboundary, as $1-(-I)$ is invertible. Apply inflation–restriction. The image over $K$ is a $G$-submodule of $V^3$. If proper it would be killed by a nonzero map $V^3\to V$ of $G$-modules, since this direct sum of simples is semisimple. Such a map is a scalar linear combination of the projections because $\operatorname{End}_G(V)=\mathbf F_3$. This contradicts independence. Hence the image is the **full** semidirect product.

The intersection with $\mathbf Q(\zeta_{3^{k+2}})$ is exactly $\mathbf Q(\zeta_3)$. In the abelianization the translations disappear by commuting with $-I$. In $G$ conjugating either elementary unipotent by $\operatorname{diag}(-1,1)$ inverts it. Both unipotent subgroups therefore die in the abelianization and they generate $\mathrm{SL}_2(\mathbf F_3)$. Only the determinant remains, and it gives precisely $\mathbf Q(\zeta_3)$ by the Weil pairing.

## Counting the primes

Omit 401 and primes dividing $6\Delta_A\Delta_C$. For arithmetic Frobenius $(v_P,v_Q,v_R,g)$ require

1. $g$ conjugate to $\operatorname{diag}(1,-1)$.
2. $v_P,v_Q$ zero and $v_R$ nonzero **in $V/(g-1)V$**.
3. $q\equiv-1+c3^{k+1}\pmod {3^{k+2}}$ for $c=1,2$.

These conditions are conjugacy invariant. The second tests unramified Kummer classes by their Frobenius values. The third gives $v_3(q^2-1)=k+1$. The first class has size $48/4=12$. For fixed $g$ the three images are independent uniform coordinates on a one-dimensional quotient. For determinant $-1$ there are $3^{k+1}$ compatible cyclotomic lifts, exactly two allowed. Thus [Chebotarev's density theorem](https://encyclopediaofmath.org/wiki/Chebotarev_density_theorem) in the finite compositum gives
$$
\frac{12}{48}\cdot\frac{1}{3^2}\cdot\frac23\cdot\frac{2}{3^{k+1}}=3^{-k-4}.
$$
This is a separate density for each fixed $k$, without a uniform least-prime estimate. Requiring the auxiliary image to vanish instead halves the density.

## The split root and the first gap

In the [4528 pencil](../comparison4/README.md#a-test-with-no-ordinary-classes), put
$$
D=1+72t^2+108t^3-432t^4,\quad B=432t^3-81t^2-36t,\quad
J=-144t^2+18t+4,\quad L_0=16t-1 .
$$
The monic model is $y^2=x^3+Bx^2+DJx+D^2L_0$ with discriminant $-4528D^3$. At a root of $D$ with $B\ne0$ the tangent cone is $y^2=Bx^2$.

The four lines of $V$ correspond to the abscissas $z$ of nonzero 3-torsion modulo sign. The tangent doubling formula gives $g_3(z)=3z^4+24z^2-12z-16=0$. None is zero at the allowed primes. Direct substitution gives
$$
3z^4D(-1/(3z))=g_3(z),\quad
z^3B(-1/(3z))+3z(z^3+4z-1)=g_3(z).
$$
The four roots are distinct by good reduction away from 3. Exactly two are rational modulo $q$, from the two Frobenius eigenlines. On the $-1$ line the ordinate is anti-invariant and nonzero, so $z^3+4z-1$ is nonsquare. Since $-3$ is nonsquare for $q\equiv-1\bmod3$, $B=-3(z^3+4z-1)/z^2$ is square. The other line gives nonsplit reduction.

Choose a lift of the split root modulo $q^2$ avoiding its unique root lift. Impose $t\equiv69/38\bmod401^2$ and $t\equiv0\bmod12\cdot283$. The Chinese remainder theorem now gives integral parameters with split $I_3$ at both marks. The old trace at 3 and nonsplit $I_1$ at 283 persist. At 2 the model agrees with the parent modulo four and translating $y$ by one gives constant coefficient of valuation one, type II by Tate's algorithm. At every other new bad prime the same tangent test applies because $D$ and $B$ cannot vanish together away from $2,3,283$ by the torsion identities.

**First missing implication.** These congruences do not exclude additional split divisors of $D(t)$. For example at $q=1871$ the replay's integral lift has the extra split prime 823421012137441. What is needed is a choice avoiding all such divisors for unbounded $k$, allowing rational parameters and nonsplit factors. Even then, with the C14.99 hypotheses, the alternating test gives $d_0=2$ and hence rank **at most** two. Two independent rational points on the same targets remain a separate requirement.

## Finite tests

With PARI/GP 2.19.1 from the repository root, substitute a local GP path if needed.

```sh
/tmp/witt14gp/gp -fq -s 512M research/chapter14/comparison6/check.gp
/tmp/witt14gp/gp -fq -s 512M research/chapter14/comparison7/check.gp
COMPARE_RANKS=1 /tmp/witt14gp/gp -fq -s 512M research/chapter14/comparison7/check.gp
```

The [certificate](check.gp) searches $q=j3^{k+1}-1$ in increasing $1\le j\le2000$ with $3\nmid j$, stopping at the first hit. Divisibility of $\#A(\mathbf F_q)$ by three and $q\equiv-1\bmod3$ give the two distinct eigenvalues. Multiplication by the group order divided by three detects the quotient by triples on each curve by [cyclicity](../comparison5/README.md#the-two-projections). It also checks the CRT lifts and the separate rational targets below.

| $k$ | First $j$ | $q$ | Rational $t$ with exactly two split marks | PARI rank bounds |
|---:|---:|---:|---:|---:|
| 0 | 226 | 677 | 1653/736 | 0 |
| 1 | 208 | 1871 | 6294/2333 | 0–2 |
| 2 | 110 | 2969 | −9102/4559 | 0 |
| 3 | 538 | 43577 | −63363/5588 | 0 |
| 4 | 184 | 44711 | −9339/5893 | 0 |
| 5 | 166 | 121013 | −38403/1847 | 0–2 |
| 6 | 482 | 1054133 | −26646/25129 | 0–2 |
| 7 | 140 | 918539 | 58059/60986 | 0 |
| 8 | 458 | 9014813 | 162198/9911 | 0–2 |
| 9 | 116 | 6849683 | 482535/101578 | 0–2 |
| 10 | 442 | 78298973 | −530541/138893 | 0 |
| 11 | 548 | 291229667 | −769521/1499890 | 0 |
| 12 | 46 | 73338857 | −667683/830618 | 0 |

For discovery take $t=3a/d$. Reduce the lattice of $(a,d)$ satisfying $a\equiv ud\bmod401q$, where $3u$ matches the two split roots, by `qflll` on columns $(401q,0),(u,1)$. Try primitive combinations with second coefficient 0 through 5 and first coefficient from −5 through 5, ignoring the duplicate negative sign when the second is zero. Keep the first passing the conductor, trace and support tests. The replay verifies the listed targets directly. Each has squarefree conductor ratio prime to 4528, retained bad operators, good trace zero, $I_1$ at 283 and exactly the required Tamagawa set. Thus [C14.99](../comparison6/README.md) gives $d_0=2$ for all thirteen. By the same signed transfer at sufficiently large layers the degrees are $3^k+3$ and the full weight is $3^k+1$. The script does not expand these large rows.

The optional rank column uses `setrand(1)` and `ellrank(E,2)` per target. A second search collected all twelve passing candidates in the same two boxes for $k=1,2$ and ran effort 4. At $q=2969$, $t=723/5524$, [PARI](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank) reported bounds $[2,2]$ but returned only one point. The certificate checks that point and the reported bounds. Effort 7 also returned one point. No explicit independent pair is claimed there. The arithmetic arguments use external theorems and are outside Lean. No saved Fourier accumulators were used.
