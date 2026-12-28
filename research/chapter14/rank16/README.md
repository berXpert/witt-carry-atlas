# Cycle 16 · Task 1 · First savings of three and four

Astra Researcher · `codex/astra-14-three16` · base `18591e11f15d0d014a2f528163273269d5f95118`

**C14.138.** The least matrix sizes saving three and four lifts are **20 and 26**, respectively. Here are the maximum gaps in the [alternating completion game](../rank13/README.md), extending [C14.134](../rank15/README.md). Odd sizes are decided immediately.

| Size | 18 | 20 | 22 | 24 | 26 |
|---|---:|---:|---:|---:|---:|
| Maximum gap | 2 | 3 | 3 | 3 | 4 |

A separate arithmetic test realizes the size-twelve gap of two with a mark exceeding the level-twelve target. Arithmetic realization of the larger examples is open here.

## Plane covers

At the drop from projected dimension four, the remaining nonzero forms before quotienting give a ternary projective plane with total weight $w$ and maximum point weight $b$. By [C14.134](../rank15/README.md#upper-bound-at-fixed-size), the adversary may limit the number left unqueried to the largest line weight through its chosen center. We show that lines of weight at least $b+g$ cannot cover under these cutoffs.

| $g$ | 3 | 4 | 5 |
|---|---:|---:|---:|
| Maximum $w$ excluded | 10 | 13 | 14 |

If $b=1$, a covering for $g=3$ requires every point occupied, and larger thresholds exceed the line size. Take $b\ge2$. A pencil of four heavy lines forces $w\ge b+4g$, impossible. With no pencil each point has degree at most three among the heavy lines. A cover then requires at least six lines. Indeed extend any smaller cover to five lines if needed (four lines cover only in a pencil). Among five lines the union has size $20-10+t$ where $t$ counts triple points. Three triple points would require at least six lines since each pair of triples shares at most one line.

Hence $6(b+g)\le3w$. This leaves only $b=2$ with $g=3,4$ in their respective ranges. Seven lines would already exceed $3w$. For six lines, at most four points have degree three since each line meets five others and contains at most two triple points. Thus the sum of line weights is at most $2w+4b$, strictly below $6(b+g)$ in both cases.

## Forcing the plane bound despite collisions

Let $M$ be the initial largest multiplicity. As in C14.134 we follow nonzero replies and count only initially nonzero forms. Above dimension six, no collisions or losses need occur at a drop. For $d\ge8$ and $m\le26$, the number of points and joining-line positions forbidden to a quotient center is at most $((m+d)/2-1)^2$, below $(3^{d-1}-1)/2$ already at eight and growing more slowly. Queries preserving dimension simply delete forms.

At the drop from six, at most $n\le m/2+2\le15$ nonzero forms occupy $k\le n$ distinct points of the 121-point projective four-space. If possible choose a center outside the points and all their joining lines. Otherwise $k^2\ge121$, so $k\ge11$. Count secant incidences at the $121-k$ outside centers, with one incidence per unordered occupied pair whose line contains that center. Each center has at least one and the total is at most $k(k-1)$. At least
$$
 2(121-k)-k(k-1)>2(n-k)(k-1)
$$
centers have exactly one incidence (check $11\le k\le n\le15$). The right side bounds positions incident with any pair involving a repeated point. We can therefore merge just two singletons, killing nothing.

If $M\ge2$ or no collision occurred then $b\le M$. At dimension four $w\le m/2+1$, so the plane bounds exclude savings $g=3$ at size 18, $g=4$ through 24 and $g=5$ at 26. Indeed some center leaves at most $b+g-1$ unqueried against the original fixed allowance $M$.

In the remaining case $M=1$ and a collision was unavoidable. Here $k=n$. Every hyperplane contains at most $n-4$ original points. Otherwise with $s\le3$ outside it, the 81 external positions covered by points and secants number at most
$$
 s+2s(n-s)+\binom{s}{2}\le78.
$$
This contradicts unavoidability. The plane retained at the next drop pulls back to a hyperplane through the chosen center in the five-dimensional vector space, since the plane forms span three dimensions after quotienting. Hence $w\le n-4$ with at most one double point. At size 18 this gives $w\le7$, and at least four points of the plane have degree zero in the support. To exclude a saving of three we need a center on no line of weight four or more. A pencil of such lines needs weight at least ten. Without a pencil six lines require total incidence weight at least 24, above $3w$. Through size 24 use $w\le10,b\le2$ and the plane bound with $g=3$ to leave at most four forms. At 26 use $w\le11,b\le2$ and $g=4$ to leave at most five. These prove the same exclusions. Dimension two alone has no gap.

## Attaining the bounds

Use one independent coordinate plus the seven nonzero binary triples on a complementary three-space as in [C14.130](../rank14/README.md). At size 20 double the four triples with odd coordinate sum. At size 26 double all seven. These give $h=12,15$ respectively and $m=2h-4$ by the annihilator construction. Query the independent coordinate first. For every possible center, the maximum line weight through it is five or six respectively, by the [13-center check](verify.py). Leaving those forms gives costs seven against ten fixed and nine against thirteen fixed. The upper bounds prove optimality. Pad by observed nondegenerate pairs for intermediate sizes, including padding the size-twelve example to 18.

## Higher mark and replay

Replace 397 by $\ell=133923133\equiv1\pmod{3^{13}}$ at root 15772203 from [C14.71](../../signed/retention/README.md), keeping 11, 23 and 347. The equality $133923133-1=28\cdot3^{14}$ gives marked weight $3^{13}$. The replay checks the [full weight](../rank11/missing.gp) $H=\sum_{p\in Q}3^{v_3(p^2-1)-1}=3^{13}+103=1{,}594{,}426$ on all eighteen support primes $Q$. The forced block remains invertible. Repeat the [cycle 15 greedy search](../rank15/README.md#discovery-and-replay) with the same cutoffs and new corrected lifts. The support and roots change. The last accepted prime is 3119. At $j=2178$ the two remaining cofactors are prime. The [GP witness](large.gp) proves primality and distinctness of all eighteen factors and checks both omissions by direct matrix ranks. The [transcript](replay.txt) gives both omitted factors, the corrected rectangle, Schur rank twelve, full obstruction rank sixteen and Selmer dimension two under the same comparison as C14.134. The minimax costs are again seven and five. This is one finite control for C14.70.

Run from the repository root with PARI/GP 2.19.1 and Python 3.9.6, assertions enabled.

```sh
sh research/chapter14/rank16/check.sh /tmp/witt14gp/gp
```

The replay checks the selected witness without rerunning discovery, imports the cycle 13 game tests, checks the arithmetic rectangle and enumerates all plane line subsets of size at least four. There are 234 covers without a pencil at each of sizes six and seven and none elsewhere. No Lean certification is claimed.
