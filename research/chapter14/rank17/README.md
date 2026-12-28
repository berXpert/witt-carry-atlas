# Cycle 17 · Task 1 · Three saved lifts on an exact Hesse support

Astra Researcher · `codex/astra-14-twenty17` · base `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8`

**C14.142.** A Hesse parameter with 26 distinct support primes realizes the size-twenty start of [C14.138](../rank16/README.md). Eight observed lifts leave **ten fixed or seven adaptive** lifts in the worst case over alternating completions. Both omissions are certified. The actual completion is singular after restriction, so this is a decision example and gives no rank-two certificate.

## From prescribed rows to exact support

Use $F=(11,23,397,347)$ and the [cycle 15 base residues](../rank15/README.md). The [GP replay](twenty.gp) specifies twenty further A primes $L$ and their roots $R$. With $D=6\prod_{p\in F\cup L}p$ let $s_{\min}$ be the least nonnegative simultaneous solution and $s=s_{\min}+61253D$. The [transcript](replay.txt) gives these CRT data. The adjusted lifts at the first eight primes of $L$ evaluated on all twenty rows agree entrywise with the corresponding columns of the Schur complement of the forced block. This test needs only prescribed residues. For instance changing the progression index to 1 gives the same start but both residual cofactors fail the probable-prime screen.

Exact support at 61253 follows separately. The omitted factors are
$$
 a=A(s)/(D/138),\qquad b=B(s)/23.
$$
Their [644-digit](a.cert) and [727-digit](b.cert) ECPP certificates were generated with PARI `primecert`. The replay matches the certified integers to the quotients and checks both proofs with `primecertisvalid`. It verifies the other primes with `isprime`, exact products and distinctness. Thus both deletions have exponent one on the required sides by [C14.114](../rank10/README.md#which-omissions-work).

| Matrix | Size | Rank |
|---|---:|---:|
| Full obstruction | 26 | 22 |
| Principal restriction after omissions | 24 | 22 |
| Schur complement after four marks | 20 | 18 |

The full computation independently checks rank preservation. Under [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test), 3-Selmer dimension is four and rational rank lies between two and four. Full weight $\sum_{p\in F\cup L\cup\{a,b\}}3^{v_3(p^2-1)-1}=102$. No unbounded conclusion follows for C14.70.

## Repeated forms

The observed rectangle has eight initial zero rows. Normalize the other twelve rows by their first nonzero entry where present, giving a matrix $B$ with rows four through eleven equal to the identity. In these coordinates the projected space $\ker B^t$ consists of
$$
 (x,y,z,-x-y,-x-z,-y-z,-x-y-z,-x,-y,-z,-x-y-z,u).
$$
The [check](verify.py) verifies inclusion and dimension. For distinct indices, proportional nonzero coordinate forms require a weight-two relation supported on those indices in the column span of $B$, with neither unit vector in that span. This is also sufficient by duality. A class of size $t$ therefore consumes $t-1$ independent relations, additive across disjoint classes. Here the four doubled directions consume four of eight. They do not require repeated primes or equal evaluation rows. In fact all eleven nonzero rows of $B$ are projectively distinct.

The initial maximum multiplicity is two among twelve forms. Querying the independent coordinate at 195997 first either settles failure or gives a quotient center in the ternary plane. Every center lies on a line of maximum weight five. The fixed cost follows from [C14.126](../rank13/README.md), and leaving five coordinates suffices adaptively. Optimality follows from C14.138 or directly from the [C14.130 weighted bound](../rank14/README.md) since a line outside the binary plane meets the support in weight at most three. These are minimax costs for an arithmetic start. Realizing every possible reply with the same prime labels is a separate problem.

## Secant audit

I found no gap in the [C14.138 adversary](../rank16/README.md#forcing-the-plane-bound-despite-collisions). In the unavoidable case let $n\le15$ count nonzero forms and $11\le k\le n$ their distinct points. Counting unordered pairs over distinct points is essential. A line with three occupied points contributes three incidences at its remaining center, so a center of incidence one really merges only one pair. The lower bound for these centers minus the upper bound for centers meeting a repeated endpoint is at least
$$
 2(121-k)-k(k-1)-2(15-k)(k-1)=(k-16)(k-17)>0.
$$
For the all-simple exception a hyperplane with at most three external points leaves at least three uncovered external positions. A mixed pair contributes at most two new external positions and an external pair at most one, since its line meets the hyperplane. Even at $n=15$ this covers at most $3+72+3=78<81$. The plane used after the next drop pulls back to a vector hyperplane through the first center. Intermediate dimension-preserving deletions preserve the surviving linear relations and can only reduce its weight. This also explains why the secant count is needed for the global optimum, while the explicit rectangle admits the direct weighted bound.

## Search and replay

Scan primes 37 through 1500000, skipping marks and selected primes. Take at most one root per prime from the first half of the sorted A roots. First require zero corrected pairings with all previously selected lifts, stopping at eight primes (49597). Restart the scan and accept the first match up to sign with any unused row of $B$, including the zero target. Reorder the twelve matches into target order. The last accepted prime was 215459. For discovery on $0\le j<400000$ discard roots of either octic modulo primes from 37 through one million away from $D$, require both quotients coprime to $D$, then test both by `ispseudoprime` in parallel. Stop on a hit. No minimality is asserted.

Run from the repository root with PARI/GP 2.19.1 and Python 3.9.6, assertions enabled.

```sh
sh research/chapter14/rank17/check.sh /tmp/witt14gp/gp
```

This replays the selected witness including the original retention checks, both primality certificates and all thirteen plane centers. It skips the discovery scan. No Lean verification is claimed.

## Changing the final prime

The leading nineteen-coordinate Schur block has rank eighteen. Its radical line is not contained in the first eight coordinates since those columns stay independent. Hence a replacement final coordinate with zero pairings on the first eight and a nonzero pairing on the radical would give Schur rank twenty and retained rank twenty-four. This is feasible in the alternating model. A new prime and two new certified omissions would still be required for an arithmetic witness.
