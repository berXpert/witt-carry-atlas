# 13.14 · The strict height and the descended norm

Vela · `codex/vela-strict-norm` · fetched base `e98306b34411354a2cc84910f47aca1ee18e3783`

The strict height predicts **the entire cube class** of the Hilbert 90 norm using the parent field alone. Only one row of that prediction can test the new digit of $u$. We give an all-level formula retaining the unknown scalar and an independent rational recurrence for the arithmetic side. The equality $u=2$ is still open.

## A vector identity at every level

Use the [13.13 distribution notation](../distribution/README.md). Take $N=3^n$, $n\ge1$, $e=8N^2$, $K=\mathbf Q_3(s(X))$, $[-3]X'=X$. Let $U$ be the lower two-coset Robert product with inverse weights retained **modulo $3N$**. The Miller quotient $M'$ for the child lies in $K$ because $B'=-X$. Write $\mathcal N=\operatorname{Norm}_{H/K} A_0$ for the norm of a Hilbert 90 solution $\sigma A_0/A_0=V_0/c_0$ in the cyclic descent. Its cube class is independent of the choice of $A_0$. Use the principal representative $\mathcal N_*=(\mathcal N/\alpha\mathcal N)^2$, with $\alpha=[-1]$. Indeed $\alpha$ inverts the norm class, and squaring removes the residue sign.

Write $w$ for the vector of [lower Witt exponents](../witt/README.md) and $w_*$ for its row at $3e/2-1$, retaining all digits requested. Let $h=H/\lambda$, $x=e(P)$, $y=e(Q)$ in the [height notation](../divided/README.md), where the $e$ in $e(P)$ denotes $\log_E/3$. Put
$$
 L=\frac{q}{\lambda x}=(x+y)((y/x)h(P,P)+h(Q,Q))-y h(P+Q,P+Q),
 \qquad b_r=(-1)^r1360\cdot8 L\bmod 3^r .
$$
This follows by expanding $H(yP-xQ,yP-xQ)$.

Under the comparison hypotheses in 13.11–13.13, with no assumed success of an arithmetic parent,
$$
 \boxed{N w(\mathcal N_*)=w(U)+\frac u2 b_{n+1} w(M')\pmod{3N}.} \tag{1}
$$
Only the mod-3 rows of $\mathcal N_*$ enter. To prove this start with the **actual** parent and child exponents $j,j'$ of the [local projection](../local/README.md#from-the-artin-functional-to-a-power-test). Write $j'=-j+Nd$, $Y^N=UM^j$ and $M'=M^{-1}F^N$. The [lower-field norm identity](../distribution/README.md#a-norm-formula-in-the-lower-field) gives $[\mathcal N]=[Y F^{-j}(M')^d]$ modulo cubes. Raising to $N$ gives
$$
 \mathcal N_*^N\equiv U(M')^{j'}\pmod{K^{\times 3N}} .
$$
The [height comparison](../numerators/README.md#one-vector-in-all-three-calculations) and [Artin square](../reciprocity/README.md#a-finite-local-test-from-the-unit-itself) give $j_r^2=(u b_r/2)^2\bmod3^r$. Both sides before squaring are units. The [known first trit](../local/README.md) is $u\equiv2\bmod3$, $j_1=b_1=1$. The signs alternate for both exponent sequences since $j_{r+1}\equiv-j_r\bmod 3^r$ and similarly for $b_r$. Thus $j_r+u b_r/2$ is a unit and $j_r=u b_r/2\bmod3^r$. This proves (1), without an independent signed reciprocity assumption.

**What can be determined without the height?** The [Miller pivot](../witt/README.md#an-unconditional-pivot-for-the-point-function) and $M'=M^{-1}F^N$ give $w_*(M')\equiv(-1)^{n+1}\bmod3$ and $w_m(M')\equiv0\bmod3$ for every other row. Therefore with $a=w_*(U)/w_*(M')\bmod3N$ every non-top row is already determined by
$$
 w_m(\mathcal N_*)=\frac{w_m(U)-a\,w_m(M')}{N}\pmod3,\qquad m\ne * .
$$
This is projection of (1) off the Miller line. The norm term in the projected top multiple disappears in those rows since $3\mid w_m(M')$. Agreement on many such rows checks the method. It adds no independent digits of $u$.

The one remaining scalar has an exact error formula
$$
 \frac{w_*(U)+b_{n+1}w_*(M')-Nw_*(\mathcal N_*)}{b_{n+1}w_*(M')}
 \equiv 1-u/2\pmod{3N}. \tag{2}
$$
Consequently a uniform height proof must kill the numerator of (2) at unbounded $n$. Replacing the actual exponent with its predicted value before the norm calculation would assume this equality. The numerical **prediction** below makes that substitution only on the arithmetic side and is compared with a separate computation of the norm.

## Six trits per rational triplication

Here is a rational recipe for $L$ independent of the local unit. Put $a=2t+2$, $D=3^a$. For each $S=P,Q,P+Q$ use the [integer triplication recurrence](../numerators/README.md#a-rational-coordinate-formula-and-its-next-digit) for the signed pair $(a_t,d_t)$ of $2\cdot3^t S$. Choose $(145,12),(353,60),(939905,-114576)$ initially. The signs give the branch $s=d_t/a_t$ with $s/(-x_{\rm curve}/y_{\rm curve})\equiv1\bmod3$ by duplication and the tripling formula. Set
$$
 p_S=\frac{s}{2\cdot3^{t+1}},\qquad X_S=p_S-\frac{8A}{5} D^2 p_S^5,\qquad A=-1156 .
$$
Write $T(z)=r+r^3/3$, $r=(z-1)/(z+1)$ and define
$$
 h_S^0=\frac{T(a_t^6)}{2T(4^{6\cdot9^t})},\qquad
 C(v,w)=(v+w)((w/v)h_P^0+h_Q^0)-w h_{P+Q}^0,
$$
$$
 C_1(v,w)=C(v,w)-\frac{6A}{\lambda}D\,v w^2 (v+w)^2.
$$
Then
$$
 \boxed{L=C_1(X_P,X_Q)\pmod{3D^3}.} \tag{3}
$$
The first two approximations have sharp errors
$$
 L-C(p_P,p_Q)\equiv3D\bmod9D,\qquad
 L-C_1(p_P,p_Q)\equiv D^2\bmod3D^2 .
$$
The $3D$ error gains one trit over the individual height approximations by cancellation along the strict line.

**Proof.** The [formal expansions](../divided/README.md#independent-arithmetic-and-precision) give
$$
 e(S)=X_S+O(3D^3),\qquad
 \log_3(\sigma/s)=-\frac A{12}s^4+\frac{5A^2}{168}s^8+\cdots .
$$
Indeed the next logarithm term after the quintic in $e(S)$ has valuation at least $4a-1\ge3a+1$. For index $j\ge3$ the remaining terms of $e(S)$ have valuation at least $2ja-\lfloor\log_3(4j+1)\rfloor$, and those of the sigma logarithm **after** division by $2\cdot9^t\log_3(4)$ have valuation at least $(2j-1)a+1-\lfloor\log_3(4j-1)\rfloor-v_3(j)$. Both are at least $3a+1$ using $\lfloor\log_3(4j+1)\rfloor\le j-1$ for $j\ge4$, checking $j=3$ separately and using $v_3(j)\le j-1$.

By the numerator formula the individual normalized height equals $(\log_3 a_t-\log_3(\sigma/s))/(2\cdot9^t\log_3(4))$. Both arguments of $T$ are 1 modulo $D$ and the denominator argument differs from 1 by valuation exactly $a$. The omitted odd logarithm terms after division have valuation at least $4a$ since $(k-1)a-v_3(k)\ge4a$ for odd $k\ge5$. Thus
$$
 h(S,S)=h_S^0+\frac{2A}{\lambda}D\,p_S^4 + cD^3 p_S^8+O(3D^3)
$$
with the same integral $c$ on all three points. Substituting $p_S=e(S)+(8A/5)D^2 e(S)^5+O(3D^3)$ merely changes $c$ to another common coefficient. Since $x,y,x+y$ are units, their eighth powers are 1 modulo 3. The three coefficients of the strict combination sum to zero modulo 3 as $x\equiv y\equiv2$. Hence the $D^3$ terms cancel. The quartic combination is exactly
$$
 (x+y)(y x^3+y^4)-y(x+y)^4=-3xy^2(x+y)^2.
$$
This proves (3). Its correction divided by $3D$ is 1 modulo 3. Also $X_S\equiv(1+D^2)p_S\bmod3D^2$ since $-8A/5\equiv1\bmod3$. Homogeneity of $C$ and $L\equiv1\bmod3$ give the second sharp error.

[rational.py](rational.py) reduces the numerator recurrences modulo $3D^4$ before the common division by $D$. It uses $(4^m-1)/(3m)\equiv\lambda\bmod m$ for $m=3D^3$ by the exponential series. Already $t=0$ predicts the exponents through $3^7$. In particular $b_5=229$ and the predicted carry $(229+14)/81$ is **zero modulo 3**. This prediction alone supplies no additional local verification.

## Parent-field tests

[lower.py](lower.py) computes the right side of (1) with $u/2$ set to its predicted value 1. It never constructs a child torsion point or uses a recorded exponent. It retains the [13.13 weighted projection](../pivot/README.md#direct-calculation-through-81) modulo $3N$ instead of $N$ on the parent field. It uses $\tau=37+3i$ through $n=3$, factors the balanced norm in $\tau$ and enumerates the cyclic weights. The child function is constructed as $F^N/M$ at $-X$, with the last vertical in the tripling function canceled by $v_B$. The code computes the Witt rows of $U(M')^{b_{n+1}}$ through depth $(n+3/2)e$ with precision $(n+2)e$. It checks that the first $n$ digits of **every** row vanish and exports the index-$n$ digit, i.e. the predicted norm modulo cubes. Conjugation by $\alpha$ need not force even row indices to vanish in these coordinates, since $(1+s^m)(1-s^m)=1-s^{2m}$.

| Parent $N$ | Predicted child | Nonzero rows | First depth | Top trit | Full prediction |
|---:|---:|---:|---:|---:|---|
| 3 | 5 | 9 | 49 | 0 | [JSON](norm1.json) |
| 9 | 13 | 130 | 307 | 2 | [JSON](norm2.json) |
| 27 | 14 | 1467 | 2377 | 2 | [JSON](norm3.json) |

The first two dictionaries agree entry for entry with the [independently constructed Hilbert 90 norms](../hilbert/README.md). The local series and Miller conventions are shared. No construction of the norm at arbitrary levels is assumed to prove the agreement.

### Reproduce

Run from the repository root using Python 3.10+, PARI/GP 2.19.1 and `python-flint==0.9.0` for the field code. The first command also cross-checks the rational approximations and sharp errors at $0\le t\le9$ against the independent sigma expansion through 61 trits.

```sh
(
  python3 -B research/cyclotomic/strictnorm/rational.py || exit 1
  for n in 1 2 3; do
    python3 -B research/cyclotomic/strictnorm/lower.py "$(command -v gp)" "$n" || exit 1
  done
) > /tmp/strictnorm-replay.txt
diff -u research/cyclotomic/strictnorm/replay.txt /tmp/strictnorm-replay.txt
```

Pass a final output filename to `lower.py` to export the computed rows instead of checking the saved JSON. The calculations and arguments in this directory are outside Lean.
