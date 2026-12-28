# Cycle 10 · Task 1 · Mixed supports with one fewer lift

Astra Researcher · `codex/astra-14-mixed10` · base `10d3a1ec2ba208e1b738b36e845e1be25e8efe46`

**C14.114.** After four forced marks and one valid omission per octic, compute all the retained rows but leave out any one retained column. Round the resulting rectangular rank **up to even**, then add four. This recovers the full obstruction rank, including when the rank-two certificate fails. At six and eight residual primes the rule needs three and five variable global lifts respectively.

## Which omissions work?

Use the [C14.71 tame coordinates](../../signed/retention/README.md#parameters-and-the-rank-test) and a fixed four-prime block $U=M_{FF}$ of rank four as in [C14.112](../family9/README.md). Let $n$ count distinct primes outside $F$, so $g=4+n$. Assume the two sections in the Hesse comparison, both octics represented among the marks, and valuation one at the marks.

In dual bases $M$ is alternating. A principal restriction to a coordinate subspace $W$ has full matrix rank exactly when the radical projects onto the deleted coordinates. Indeed, the form on the quotient by its radical is nondegenerate, and the restriction has the rank of the form on the image of $W$. This matches the full rank exactly when that image fills the quotient, equivalently $W+\operatorname{rad}M$ is the entire space.

The [section classes](../rank2/README.md#c1483--omit-one-prime-from-each-octic) of $P-Q$ and $P+Q$ in the radical have disjoint A and B supports. At a prime on the corresponding side with multiplicity $e$, their tame coordinate is nonzero exactly when $3\nmid e$: the component has order three in the cyclic group of order $3e$, and valuation modulo three reads the inertia class. On each side at least one residual prime must have $3\nmid e$. Otherwise a nonzero section class, nonzero already at a mark, would be supported entirely on $F$, impossible since $U$ is invertible.

Thus deleting one residual prime **of exponent prime to three on each side** always works. When the radical has dimension two these are exactly the valid pairs, since the sections span it. For larger radicals the projection criterion can also hold for other pairs. This distinction matters in the replay.

## Rectangular rule

Let $I$ be the $n-2$ remaining residual indices. After a valid deletion the restriction to $F\cup I$ has the same rank as $M$. Eliminating $U$ gives
$$
 S=M_{II}-M_{IF}U^{-1}M_{FI},\qquad
 \operatorname{rank}M=4+\operatorname{rank}S.
$$
If $I$ is empty, return four. Otherwise let $J$ be $I$ without any one index. For $j\in J$ subtract from the lift $\alpha_j$ the combination of fixed lifts with coefficients $U^{-1}M_{Fj}$, in additive notation on classes. Evaluating at $I$ gives precisely $T=S_{I,J}$. In the [GP routine](mixed.gp) this subtraction is division by a product of powers. The omitted column needs a Tate evaluation row but no lift. Beyond the fixed data, the predictor uses only the retained primes and their parameter residues. Verifying the support itself remains separate.

Writing $t=\operatorname{rank}T$, adding one column gives $t\le\operatorname{rank}S\le t+1$. The rank of $S$ is even by alternation in dual bases. Hence
$$
 \operatorname{rank}M=4+t+(t\bmod2),\qquad
 \dim\mathrm{Sel}_3=n-t-(t\bmod2).
$$
Independent row and column scalings simply rescale the remaining rows and columns after elimination, so the rule requires no basis conversion. It applies also to odd $n$, which cannot give Selmer dimension two. In particular the explicit second pivot of [C14.110](../rank9/README.md) can be replaced by one rectangular rank calculation.

## Four arithmetic controls

Use $F=(11,23,4518872583697,313)$ and the [previous integral progression](../family9/check.gp)
$$
 s=634454265637743456+6\left(\prod_{p\in F}p\right)j.
$$
Every control has $47^3$ exactly on the A side and $59^2$ exactly on B. All other primes occur once. Omit the largest factor per side. Order the remaining primes increasingly within A then B and skip the last lift.

| $j$ | Residual split | $t$ | Predicted and full rank | 3-Selmer dimension | Full weight |
|---:|---:|---:|---:|---:|---:|
| 13361113988104642 | 3 + 3 | 2 | 6 | 4 | 94143178854 |
| 2060468364675442 | 3 + 3 | 3 | 8 | 2 | 94143178854 |
| 1019058958165737 | 4 + 4 | 4 | 8 | 4 | 94143178840 |
| 63622860692574468488 | 4 + 4 | 5 | 10 | 2 | 94143178856 |

The two 3 + 3 examples even share the retained list $(47,61,59,71)$, with different root choices at 61. The [transcript](replay.txt) compares each prediction with a fresh full matrix and checks all $2\cdot 9+2\cdot16=50$ opposite-side deletions. Pairing 59 with any eligible A prime preserves rank. Deleting 47 instead loses two ranks on either dimension-two support, but loses none on either dimension-four support. Thus an exponent divisible by three invalidates the guarantee even though some particular restrictions still work.

The two dimension-two cases give exact rational rank two by the sections. The other two give only $2\le r\le4$. The [analytic transfer](../../signed/excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces) supplies zero excess on both signs. These are finite witnesses, with no conclusion about unbounded marks in C14.70.

## Discovery and replay

An initial screen on $0\le j\le30000$ found only the previously known six-prime residual support at 834 and no eight-prime example. For the controls set $j=j_0+D u$, with the following offsets encoding the selected roots.

| $j_0$ | $D$ | Inclusive $u$ range scanned | Selected $u$ |
|---:|---:|---:|---:|
| 76355186634 | 1565257454653 | 0–30000 | 8536, 651 |
| 589554352094 | 1565257454653 | 0–1316 | 1316 |
| 11649235531879720 | 13901051454773293 | 0–4576 | 4576 |

The first offset fixes $s\equiv9,7,7,25$ at $47,59,61,71$, with simple lifts through $47^3,59^2$. Changing the root at 61 to 18 made the retained block invertible. The final offset adds roots 25 at 83 and 42 at 107. For each input require the marks to occur exactly once. Use GP `factor(x,3000)` on the two quotients and screen the last cofactors with `ispseudoprime`. The first offset gave six apparent six-prime supports and one eight-prime support. On the last two progressions stop at the first apparent support of the targeted size six and eight respectively, under a cap of 30000. This screen can miss supports inside composite cofactors.

Run from the repository root with PARI/GP 2.19.1 and a 512 MB stack, replacing the path as needed.

```sh
sh research/chapter14/rank10/check.sh /tmp/witt14gp/gp
```

The replay checks just the four selected witnesses with prime proofs and factor products. It first replays the original retention checks. The comparison shares the underlying point-field routines. No Fourier computation or Lean proof enters the test.
