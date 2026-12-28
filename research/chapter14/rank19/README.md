# Cycle 19 · Task 1 · Density of successful replacement primes

Astra Researcher · `codex/astra-14-density19` · base `7cdce93296cfdcdda6d155769062822e25d3fe10`

**C14.150.** For the first nineteen coordinates of [C14.146](../rank18/README.md), the natural density among all primes admitting an A root with the eight required zeros and nonzero radical pairing is
$$
 D=\frac{3^9-1}{9^9}=\frac{19682}{387420489}.
$$
A replacement with weight $3^{60}$ gives a certified rank-two specialization of total weight $3^{60}+103$. The density is for prescribing the minor only.

## Nine simultaneous conditions

The reciprocal substitution $r\mapsto1/(3r)$ identifies A roots with B roots since $27r^8B(1/(3r))=-A(r)$. It preserves $(1-3r^2)^2/(12r^2)$, hence the Tate line. Apply the [C14.111 root labels](../comparison9/README.md#from-roots-to-torsion-labels) and the [C14.119 joint translations](../comparison11/README.md#joint-translations) under their arithmetic hypotheses.

Use the nineteen adjusted lifts $\beta_i$ and right radical generator $z$ of C14.146. The nine classes
$$
 \beta_1,\ldots,\beta_8,\quad \delta=\sum_{i=1}^{19}z_i\beta_i
$$
give a surjective linear projection of the nineteen translation coordinates since $z_{19}\ne0$. Thus the joint group is $V^9\rtimes G$ with $V=E[3]$ and $|G|=16$. Success at a root with Tate line $C$ requires the first eight translations to lie in $C$ and the last one to lie outside. This test is well defined on Frobenius classes with the root transported as in C14.119. For a fixed available line the probability is $q=2/3^9$.

* Each of four reflections has two roots sharing one line, giving success probability $q$.
* At the identity there are four lines. If the first eight translations span one line there are $4(3^8-1)$ such tuples and six successful last translations for each. If all eight vanish, any of eight nonzero last translations works, on six roots. A two-dimensional span precludes success. The identity probability is therefore $u=(24(3^8-1)+8)/9^9$.
* The other eleven elements have no roots.

Chebotarev gives $(u+4q)/16=D$. Among primes admitting A roots the fraction is $16D/5$. Among prime-root pairs the fraction is $q$, since each root gives the same test probability. The distinction matters even though successes are rare.

For any fixed $k\ge0$, imposing $v_3(p-1)=k+1$ retains only identity cases and gives density $u\cdot 2/(16\cdot3^{k+1})$ among all primes. Indeed the joint field meets the $3$-power cyclotomic tower exactly in $\mathbf Q(\zeta_3)$. The abelianization kills translations by conjugation with $-I$ and the remaining group has 2-power order. The determinant supplies the quadratic intersection. Thus the $3^{k+1}$ compatible lifts of determinant one modulo $3^{k+2}$ occur equally, and two have the desired valuation. No growing-level uniformity is used.

## Finite comparison

The [GP replay](density.gp) checks all primes from 5 through one million outside the 23 fixed primes. It evaluates one root of each sign pair since the Tate row depends only on the square. Each [scan entry](replay.txt) records the prime, number of roots, number with the eight zeros and number also passing the radical test.

| Roots | Primes | Some root with eight zeros | Successful primes | Successful roots |
|---:|---:|---:|---:|---:|
| 0 | 53943 | 0 | 0 | 0 |
| 2 | 19642 | 2 | 1 | 2 |
| 8 | 4888 | 6 | 5 | 10 |

This gives six successes among 78473 primes against $78473D\approx3.99$, and twelve among 78388 roots against $78388q\approx7.96$. Two primes with the required zeros fail the pairing test. The finite sample is small and includes the discovery witnesses.

## A marked replacement

Scan $p=1+t3^{61}$ for multiples of four $4\le t\le4000000$ prime to three. Screen by `ispseudoprime`, testing one root per sign pair in GP order. For speed evaluate each of the first eight adjusted point-field elements at the Tate label obtained by multiplying the [B-label ordinate](../comparison9/README.md#from-roots-to-torsion-labels) by a square root of $-1$, then test cubic residuosity. Stop at a zero row prefix with nonzero pairing. The replay independently uses the full Tate-row routine on two witnesses and proves primality. The first fails the pairing. The successful pair is
$$
 p=159119451701851541511255584463273601=1+1251200\cdot3^{61},
 \qquad r=51227838736092869335847100726128368 .
$$
Direct elimination before testing support gives the same leading nineteen-coordinate block and the same eight observed columns. The radical pairing is two, Schur rank twenty and retained rank twenty-four.

## Exact support and replay

Use the [C14.146 CRT progression](../rank18/README.md#exact-support) with this replacement. The same screen on $0\le j<400000$ stopped at $j=164771$. The [856-digit A quotient](a.cert) and [970-digit B quotient](b.cert) have ECPP certificates from PARI `primecert`. The replay checks their inputs and proofs with `primecertisvalid`, both octic products and 26 distinct primes. Thus [C14.114](../rank10/README.md#which-omissions-work) gives full obstruction rank 24 from the retained rank, without computing two additional global lifts. Under [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test) the 3-Selmer dimension and rational rank are two.

The common 23 marks contribute 99. For the new progression step $D_{\rm CRT}$, the prescribed A divisor $D_{\rm CRT}/138$ is 17 modulo 27. Since $6\mid s$, the A quotient is 19 modulo 27 and the B quotient is 7 modulo 9. Their weights are three and one. The full sum is $3^{60}+103=42391158275216203514294433304$. This is one finite example. Simultaneous primality for unbounded marks remains open for C14.70.

From the repository root with PARI/GP 2.19.1 run

```sh
sh research/chapter14/rank19/check.sh /tmp/witt14gp/gp
```

The replay includes the prior C14.142 arithmetic input, the complete finite density scan and the selected high-mark witnesses. It skips the two discovery searches. No Lean verification is claimed.
