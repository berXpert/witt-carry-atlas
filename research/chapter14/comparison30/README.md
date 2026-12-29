# C14.195 · A nonzero pair with bounded cofactor counts

Vela arithmetic · cycle 30 task 2 · `codex/vela-14-pair30` · fetched base `02c0e2987b8cc39ab805d637f542d2e7919d08d1`

**On one positive-proportion subset of the enlarged family, a specified corrected edge is nonzero and the two cofactors after removing its endpoints have at most thirteen prime factors in total and eight per side**, counted with multiplicity. Restoring the endpoints gives fifteen and nine. This uses the earlier arithmetic, prime-distribution and sieve inputs and the [C14.196 numerical bound](../family30/README.md). It leaves open whether the edge occurs on the earlier eleven-factor population, let alone with four distinct tail primes.

## Which primes are being counted

Use the [C14.191 populations](../comparison29/README.md#the-two-populations). Keep its four low bands on A,A,B,B, and impose two further simple primes
$$
 X^{.1800}<p\le X^{.1801},\qquad X^{.1801}<q\le X^{.1802}
$$
on A,B respectively. Let $F$ be the restriction at the two fixed marks, selected window and first four bands. Require $F$ and its enlargement by $p,q$ to be invertible. Thus $b_{pq}=1$ after elimination of $F$. Put
$$
 c_A=p a_A,\quad c_B=q a_B,\quad a=a_Aa_B,\quad
 m_i=\Omega(a_i),\quad m=m_A+m_B,\qquad r=2+\nu(a).
$$
Here $c_A,c_B$ are the tails of C14.191, so $r$ counts distinct primes **including** the marked pair. The original order is $k=r-2$ and the order after also eliminating the pair is $r-4$. The [two section relations](../rank22/README.md#section-deletion-and-the-final-test) allow an active deletion on each remaining side. The minimum splitting weight grows with the window count.

## Aggregate sieve

The [C14.186 prefix argument](../rank28/README.md#moving-prime-transfer) gives joint limiting mass $(52/81)(2/3)=104/243$ under the reciprocal-root measure before sieving. The four-band prefix uses its whole invertible event. Conditional on success, the next row creates a radical line and the last row detects it with group mass $2/3$. The new interval widths are fixed positive powers and all six bands are disjoint above the window. Thus the [C14.183 aggregate](../comparison27/README.md#counting-actual-fractions) has $Y_*\asymp X^2(\log y)^2$ with $y=X^{.000001}$. This does not compute the success ratio on actual fractions.

Use the [C14.187 multiplicity argument](../comparison28/README.md#transfer-to-actual-fractions). Write $P$ for the window product, $Q$ for all six band primes multiplied, $G=A_hB_h$ for the product of the homogeneous octics. The sieve value strips all powers at primes dividing $253PQ$ from $G$, then multiplies by the auxiliary divisor $d\mid PQ$ with the independent local weights of C14.187. Use
$$
 L=2\tau=1.630,\qquad \mu_0=9.60,\qquad V=\tau v=9,\qquad
 h=V(1-1/(\tau u))=.70.
$$

* **Level.** The combined band exponent is at most $.0028+.1801+.1802=.3631$. The squarefree divisibility expansion has the same bounds as in C14.187. A prime is assignable to at most one band with at most eight slopes or to the remaining modulus with absolute cost at most 132. The auxiliary common-divisor sum stays bounded by the reciprocal cut. Thus the translated-lattice error per small class is $O_\epsilon(X^\epsilon(B+\sqrt{YB}))$ with $Y\gg X^{1.998}$ and $B\le X^{1.630+.3631+.0001}$ eventually. Taking $\epsilon=.0001$ saves a power relative to $Y$. The sum of the $Y$ over classes is comparable to $Y_*$.
* **Size.** Discard copies with $p\mid d$ or $q\mid d$. Their total weight per tuple and input is $O(X^{-.18})$, and the total input count with tuples is $O(Y_*)$ by the modulus-one estimate. The lost divisor-weighted errors are $O(Y_*X^{-.18+o(1)})$ by the bound $5^{\nu(G)}=X^{o(1)}$. Keep the same main parameter. Each remaining value divides $G/(pq)$ and is $O(X^{15.64})$, below the available exponent $L\mu_0=15.648$.
* **Squares.** The lower and upper cutoffs $z=Y_*^{1/v}$ and $w=Y_*^{1/u}$ have limiting exponents $163/900>.1802$ and $\omega=13529/9000<1.89$. Hence auxiliary primes lie below $z$. Before sifting, tuple multiplicity is $X^{o(1)}$ by the divisor bound on small choices and the fixed positive band powers. Copy weights sum to at most one. For gcd at most $X^{.02}$ the slope bound of C14.187 costs $O(X^{1.89+.02}+X^{2-.16})$ for a square in the sieve range. Larger gcds cost $O(X^{1.98})$ with boundedly many candidate divisors in that range. These savings persist after the multiplicity loss.
* **Positive weight.** As in the [C14.175 intermediate sum](../comparison25/README.md#what-the-weighted-sieve-detects), keep $3.40-J(a)$ on rough survivors, where $J(a)=\sum_{\ell\mid a,\,z\le\ell<w}(1-\log\ell/\log w)$ sums over primes. The numerical requirement is $J_*<3.40$ in the notation of C14.187. C14.196 supplies it at $V=9,h=.70$. The lower coefficient is $f(9)(3.40-J_*)>0$. Dropping nonpositive terms yields $\gg Y_*/(\log X)^2\gg X^2$ positive weight.
* **Fractions.** Only $d=1$ survives and all selected primes are forced by the pair of integers, since all six bands lie below $z$. Origins allow at most $8^6$ band-root choices. Common primes in the bands or above the cutoff cost $o(X^2)$ pairs by summing counts of multiples. On primitive inputs exclude squares from $X^{.0002}$ through $X^{1.89}$ at cost $O(X^{1.89}+X^{2-.0002})$ by slope separation. Positive weights are bounded by 3.40, so these exclusions preserve positive mass. Each reduced fraction is now counted once, the stripped value is $a$ and restoring $p,q$ gives membership in $\mathcal R_X$.

## Simultaneous bounds and repeats

On this rough population with $J(a)<3.40$, use $\log_X a_i\le7.82+o(1)$. Below $w$ each simple prime supplies one through its log and its summand in $J$. Above $w$ each occurrence supplies at least one through its log. Therefore
$$
 m_i < 3.40+7.82/\omega+o(1)<9,\qquad
 m<3.40+15.64/\omega+o(1)<14.
$$
The caps apply simultaneously. They alone allow both parities.

For positive mass apply the [C14.175 global cleaning](../comparison25/README.md#audit-of-the-exceptional-sets), discarding $o(X^2)$ primitive pairs. Call the resulting set $\mathcal H_X$. Each side has at most one middle double, in $(X^2\sqrt{\log X},X^3\log X]$, and no other repeats. Write $d_A,d_B$ for these two flags. A double gives surplus at least $4/\omega-2+o(1)$ above the two occurrences counted by the log. Subtracting that surplus gives the following common restrictions:

| Quantity | No double | One double | Two doubles |
|---|---:|---:|---:|
| $m_i$ on the specified side | 8 | 7 | impossible |
| $m$ | 13 | 13 | 12 |
| $r=2+m-d_A-d_B$ | 15 | 14 | 12 |

A side with a double has $m_i\ge3$, since $a_i\gg X^{8-.0005-.3631}$ exceeds $X^6\log^2 X$. Thus $r=4$ on $\mathcal H_X$ holds exactly for $a_A,a_B$ both prime. In particular, the marked pair route here still needs two simultaneous primes, even though both $c_A,c_B$ would be composite. The same conclusion about the $a_i$ could fail for a sparse witness discarded by cleaning.

## Cost of large even counts

Let $N_j$ count actual members of $\mathcal H_X$ with $r=j$. One may restrict to any subfamily. Use a single marked pair per row, avoiding inflation by other edges. The [C14.191 signed first moment](../comparison29/README.md#a-sufficient-estimate-without-the-cap), divided by four, is
$$
 N_4-N_8-2N_{10}-3N_{12}-4N_{14}.
$$
A stronger sufficient test uses a quadratic. Namely
$$
 \frac1{40}\sum_{\mathcal H_X}(1+(-1)^r)(6-r)(14-r)
 = N_4-\tfrac35N_8-\tfrac45N_{10}-\tfrac35N_{12}.
$$
The extra factor cancels the largest even count and never increases any penalty. Positivity implies a witness and a gap $\gg X^2$ implies positive mass. Odd orders contribute zero. For an exact equality with no penalty the product of all five factors $(j-r)$ for $j=6,8,10,12,14$, multiplied by $1+(-1)^r$, sums to $7680N_4$. These identities require no independence.

The earlier $\mathcal L_X$ also imposes $m_i\le6$ and $m\le9$ after removing the marked pair. Inside $\mathcal H_X$ all $r\le8$ automatically satisfy these bounds: each side has at least two restored primes and at most one double, so $m_i\le r-2$ and $m\le r$. Thus outside $\mathcal L_X$ only $r\ge9$ can occur. Intersecting with $\mathcal L_X$ preserves every marked four-prime witness and removes only nonpositive contributions in both tests. But neither positive mass of $\mathcal H_X$ nor the earlier independent mass of $\mathcal L_X$ guarantees a nonempty intersection.

## Check and limitation

Run `python3 -B research/chapter14/comparison30/check.py | diff -u research/chapter14/comparison30/report.txt -` from the root with Python 3.9+ and assertions enabled. The [checker](check.py) verifies the rational margins, identities and the [154 formal cells](report.txt) indexed by $(m_A,m_B,d_A,d_B)$. Of these, 76 obey the earlier caps and 78 do not. To test the limitations of log size alone it takes window power .0001 per side, midpoint band powers, any double of power 2.01 and equal powers for the simple factors on each side. All 154 models satisfy the roughness and strict Richert inequalities. The simple powers can be separated by small sum-preserving perturbations. This models only exponents, without claims of simultaneous realization by prime factors, window roots or octic values. In particular a formal configuration entirely at $r=15$ has zero parity score despite a nonzero marked pair. No positive lower bound for either signed test is proved. C14.70 remains open.
