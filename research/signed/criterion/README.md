# 14.3 · A conductor criterion for centered quartic cancellation

Astra Researcher · `codex/astra-quartic-rule` · fetched base `fe3a7c66b73fd8cc888bc183885af80be556eb6c`

**Centering cuts short a deeper raw cancellation on 386.** On 731 the raw term survives. Both twists have the same [centered entry valuations](../quartic/README.md) and the same conductor correction depth. Splitting the determinant *before* centering explains why they differ. It also gives a stopping rule on the two modular-symbol layers.

## The conductor comparison

Use the [Atlas normalization](../determinant/README.md#two-comparisons) with generator 4. Put $A=(a,b)=[T^2]F$, $J=(x,y)=[T^4]F$ and $C=[W^2]\left(Y^{-H_i/2}F^i\right)_i$ in plus, minus order. Write $Q=[C,A]$, $[u,v]=u^+v^- - u^-v^+$, and $v=v_3$. Here $N$ is the conductor, $4^h=\pm1/N$ in $1+3\mathbf Z_3$, $H_+=h+3/4$, $H_-=h+1/4$. Work under bounded signed interpolation and the double zero of each branch.

Subtract the two centering terms $(H_i-2)(H_i-4)/8$. The quadratic in $h$ cancels, giving
$$
 Q=\underbrace{xb-ya}_{\Delta}+\underbrace{(5-2h)ab/16}_{K}.
$$
The correction needs only $A$ and the conductor. In particular
$$
 \mu=v(5-2h)=v((32N)^2-1)-1,
 \qquad u=v(\Delta),\qquad w=\mu+v(a)+v(b).
$$
Indeed $4^{5-2h}=(32N)^2$. For $z\in\mathbf Z_3$, $v(4^z-1)=1+v(z)$ by cubing $1+3$ repeatedly and continuity, with $v(0)=\infty$. Thus $\mu\ge j$ exactly when $32N\equiv\pm1\bmod 3^{j+1}$. For $u\ne w$ take $v(Q)=\min(u,w)$. If $u=w<\infty$ the next test compares $\Delta/3^u$ and $-K/3^u$.

One can run the test on raw coefficients alone, including the equal-depth case. At step $j\ge0$ compute
$$
 P=N^{2ab}\,4^{16(xb-ya)+5ab}\pmod{3^{j+2}}.
$$
Here $N^{2ab}$ means $(N^2)^{ab}$. For the exact inputs $P=4^{16Q}$ in $\mathbf Z_3$. The first $j$ at which $P\ne1$ gives $v(Q)=j$. At that step $(P-1)/3^{j+1}\bmod3$ equals $Q/3^j\bmod3$ by the binomial formula. The algorithm uses ordinary integer powers of residues and modular inverses for negative exponents. The precision test below bounds the allowed steps. Agreement through a cutoff gives only a lower bound.

## The two twists and two controls

| $d$ | Modulus | $\Delta$ | $K$ | $Q$ | $\mu$ | $v(ab)$ | $v(Q)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 386 | 81 | 0 | 27 | 27 | 1 | 2 | 3 |
| 731 | 27 | 18 | 0 | 18 | 1 | 2 | 2 |
| 371 | 27 | 9 | 9 | 18 | 1 | 1 | 2 |
| 265 | 243 | 70 | 11 | 81 | 0 | 0 | 4 |

These splits follow by undoing centering in the [exact finite jets](../contact/jets.txt). The six-trit [numerical comparison](../quartic/replay.txt) further gives $v(\Delta)=5$ on 386. The finite lower bound of four already suffices. On both 386 and 731 the ratios $x/a,y/b$ are integral. Their residues modulo three are $(1,1)$ and $(2,1)$ respectively. On 386 they still agree modulo nine, while $(5-2h)/16$ has valuation one. Thus in $Q/(ab)$ the first surviving trit comes from the conductor adjustment. On 731 the ratios already differ modulo three. This resolves the apparent tie between the [centered products](../quartic/README.md#what-the-degree-forces) without any height calculation.

On **21 of 38** twists the raw term has smaller valuation. On **five** the conductor correction has smaller valuation. Of the **twelve** ties, five add no further trit, six gain one and 265 gains four. Thus taking only the minimum of the new terms fails on seven curves. The power test uses higher residues on these rows. The split depends on the raw coordinate and generator fixed above.

## Sharp budgets for independent raw residues

The [linear correction](../determinant/README.md#why-the-finite-precision-suffices) leaves error in $T^2D_n$. Plus layer $2k+1$ supplies $(a,x)$ through $(k+1,k)$ trits and minus layer $2l$ supplies $(b,y)$ through $(l,l)$ trits, with $k\ge0,l\ge1$. The extra plus trit at degree two matters. Fix $N$ and allow **independent lifts** in these four residue classes.

Set $E=\min(v(a),v(x))$, $G=\min(v(b),1+v(y))$. The largest guaranteed number of trits of $Q$ is
$$
 B=\min(k+G,l+E,k+l).
$$
To prove this, write $Q=xb-ya+\theta ab$ for $\theta=(5-2h)/16$. The linear variation in $x,a$ has minimum valuation
$k+\min(v(b),1+v(\theta b-y))=k+G$,
and that in $y,b$ has minimum
$l+\min(v(a),v(x+\theta a))=l+E$.
The mixed terms have minimum $k+l$ from $xb$. These formulas hold for any representative. After subtracting the representative value and dividing by $3^B$, the variation is a multiaffine polynomial in four independent lift parameters with at least one unit nonconstant coefficient. Modulo three this polynomial takes all three values. Indeed select a variable occurring in a surviving monomial and specialize the other variables so its nonzero multiaffine coefficient is nonzero. This is possible by successive evaluation at zero and one. Varying the selected variable then gives the entire field. Thus if $Q$ vanishes through $B$ trits both valuation $B$ and a higher valuation are possible.

For $q=v(Q)<\infty$ the componentwise minimal budgets are therefore
$$
 k_0=q+1-G,\qquad l_0=q+1-E.
$$
In fact $q\ge E+G-1$ and $q\ge E$, so $k_0\ge0,l_0\ge1$ and $k_0+l_0\ge q+1$. These budgets are sharp in the independent-residue model. Full layer errors can correlate the two coefficients, and the proof makes no optimality claim with such information.

### Adaptive stopping without knowing the answer

1. Start at $k=0,l=1$. The visible residues give $e=\min(E,k)$, $g=\min(G,l)$ and $B=\min(k+g,l+e)$. Test $P$ for $0\le j<B$. Return on the first failure.
2. Otherwise $q\ge B$. If $B<k+l$, increment $k$ when $k+g=B$ and $l$ when $l+e=B$, using the old budgets for both decisions. In the first case $g=G$ and $k<k_0$. The second case gives $l<l_0$.
3. If $B=k+l$ then $E\ge k,G\ge l$. At depth $k+l-1$ only $-ya$ can contribute. Hence either $a\equiv0\bmod3^{k+1}$ or $y\equiv0\bmod3^l$. Increment $k$ in the former case and $l$ in the latter, both if applicable. For the first increment, if $E>k$ use $k_0\ge E$. If $E=k$ the extra zero in $a$ gives $q\ge k+G$, hence $k_0>k$. For the second, if $G>l$ use $l_0\ge G$. If $G=l$ the extra zero in $y$ gives $q\ge l+E$, hence $l_0>l$.

Each unsuccessful round raises at least one necessary budget. With sufficient input precision and finite $q$, the procedure terminates at the minimal pair. The inferred plus and minus layers are **9, 4** for 386 and **7, 2** for 731. The program masks the existing raw table to these cutoffs. It does not newly enumerate the modular symbols.

## Transfer to the height determinant

For $D=[C,R]$, $\delta=[A,R]$, take a sign $p$ attaining both minima $s=\min_i v(A_i)$ and $r=\min_i v(R_i)$. The identity
$$
 A_pD=R_pQ+C_p\delta
$$
shows that $v(C_p)+v(\delta)>r+q$ suffices for $v(D/3^r)=q-s$. Thus only $\max(0,r+q+1-v(C_p))$ vanishing trits of $\delta$ are required. This holds for the supplied height rows and uses the plus sign first if both qualify. In particular four trits suffice on 386 and three on 731. Equality of the two term valuations in this transfer would require another unit comparison. An exact tie follows separately from the [leading-vector comparison](../unit-tests/README.md#the-height-tie-on-both-samples) under its external inputs.

## Reproduce

Run `sh research/signed/criterion/check.sh` from the repository root with Python 3.10+. [criterion.py](criterion.py) predicts the valuation and surviving trit from $N,A,J$ before comparison with the stored $Q,D$. It verifies the independent budgets on all 38 rows, checks eight finite splits separately and exercises all $3\cdot9^4$ synthetic inputs with $0\le h<3$ and the four entries in $[0,8]$, comparing outputs where the valuation is below two. A separate zero-residue control must remain inconclusive. [replay.csv](replay.csv) records the inferred layers, leading digit, analytic and primitive arithmetic valuations, sufficient trits for the height comparison, raw and conductor depths, and excess over their minimum.
