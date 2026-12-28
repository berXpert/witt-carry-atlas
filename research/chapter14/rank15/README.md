# Cycle 15 · Task 1 · A sharp size-twelve arithmetic start

Astra Researcher · `codex/astra-14-twelve15` · base `b760d5453bd9503b6c3511f47042190de7446653`

**C14.134.** The largest fixed minus adaptive worst-case cost in the [alternating completion model](../rank13/README.md) is **two** at each size $m=12,14,16$. An arithmetic $12\times4$ observation attains it. The costs are seven and five **additional** lifts. The actual obstruction has rank sixteen. The minimax adversary still ranges over all alternating completions, with no requirement to realize each reply arithmetically.

## Upper bound at fixed size

Keep the [C14.130 notation](../rank14/README.md). Initially there are $N$ nonzero coordinate forms, with largest multiplicity $M$. Thus to exclude a saving of three it suffices to force queries of all but at most $M+2$ of these forms. We can assume the question is undecided. At each stage $h\le(m+d)/2$ for the hidden count and projected dimension. Deleting a coordinate without a dimension drop preserves all proportionalities among surviving forms.

At a drop from $d\ge6$, before taking the adversary's hyperplane, there are at most
$$
 n=(m+d)/2-1
$$
remaining points counted with multiplicities in projective dimension $d-2$. Choose a quotient center outside all the points and all lines joining distinct points. The excluded set has size at most $n+2\binom n2=n^2$, because each ternary line contains four points. For $m\le16$ this is at most 100 at $d=6$, below the 121 available centers. Increasing $d$ by two more than triples the available count and increases $n$ by one. Thus the adversary can prevent both new zero forms and new proportionalities until dimension four. The case starting in dimension two has gap zero by C14.130.

At the drop from four, the remaining nonzero forms give a weighted projective plane of total weight $w\le m/2+1\le9$, with current maximum $b\le M$. For a reply center $p$, points at $p$ disappear and the other points on each line through $p$ become proportional. In dimension two the fixed and adaptive costs coincide. Therefore the adversary can limit the number of originally nonzero forms left unqueried to the heaviest line weight through $p$. Call a line heavy if its weight is at least $b+3$.

**The heavy lines cannot cover.** A cover by concurrent lines needs all four lines through the center, of combined union weight at least $4(b+3)-3b>9$. Otherwise three lines form a triangle. Their union weighs at least $3(b+3)-3b=9$. Equality forces all weight onto the triangle, each vertex to weigh $b$, and each side to have weight $3-b$ away from the vertices. A fourth line through a vertex then has weight at most $b+(3-b)=3$. A fourth line avoiding the vertices has weight at most $3\min(b,3-b)\le3$, since $b$ is integral. Neither can be heavy, and a triangle alone misses four points. The adversary can take an uncovered center.

This proves the upper bound. The [binary triples example](../rank14/README.md#the-first-gap-of-two) supplies equality in size twelve. Adjoin an already observed nondegenerate alternating pair once or twice to preserve the projected space and both costs. More generally, repeating each of the seven triples $t$ times while keeping one independent coordinate gives $h=7t+1$, $d=4$ and minimal size $14t-2$. After querying the independent coordinate every center lies on a line of weight at least $3t$, so the gap is at least $2t$ against the fixed cost $7t+1-t$. This supplies a linear lower bound for larger even sizes. The exact optimum beyond sixteen is open here.

## Arithmetic realization and omissions

Use the [cycle 11 parameters](../rank11/README.md) with forced block $F=(11,23,397,347)$. The [GP replay](twelve.gp) lists twelve retained A primes and their roots. Set $D=6\prod_{p\in F\cup L}p$ for this list $L$, take the least nonnegative CRT solution $s_{\min}$ and put $s=s_{\min}+18908D$. The [transcript](replay.txt) records the two omitted factors
$$
 A(s)/(D/(6\cdot23)),\qquad B(s)/23 .
$$
Both are prime. All eighteen factors are distinct, so both omissions have valuation one on the required sides by [C14.114](../rank10/README.md#which-omissions-work). The full GP calculation independently checks equality of the ranks before and after deletion. Both are sixteen, and the Schur block has rank twelve. Under the [Hesse comparison](../../signed/retention/README.md#parameters-and-the-rank-test) this gives 3-Selmer dimension and rational rank two. This single support gives no unbounded family for C14.70.

The four observed primes are $47,61,251,313$. Their adjusted lifts give zero on those four rows. After row scalings the next eight rows are
$$
 (1,1,0,1), (1,0,1,1), (0,1,1,1), e_1,e_2,e_3,e_4,0 .
$$
The kernel of the transpose therefore has coordinates $x,y,z,-x-y,-x-z,-y-z,-x-y-z,u$ up to scalings. This realizes precisely the binary triples and an independent coordinate. The independent query is the row at 1187. The [Python check](verify.py) computes both costs directly from the GP rectangle without using the full rank.

## Discovery and replay

Scan primes from 37 through 50000 excluding the marks, trying A then B and the first half of each sorted root list up to sign. Accept at most one root per prime. First require a zero corrected row against every previously accepted lift until four lifts are chosen. Then accept the first match to any still missing target row above, up to sign, stopping at 2039. Reorder into the displayed target order. Scan $0\le j\le300000$ until both cofactors are coprime to $D$ and pass `ispseudoprime`. The replay verifies the selected witness with `isprime`, without repeating the search or claiming minimality.

Run from the repository root with PARI/GP 2.19.1 and Python 3.9.6, assertions enabled.

```sh
sh research/chapter14/rank15/check.sh /tmp/witt14gp/gp
```

The replay compares the GP transcript including the original retention checks, reruns C14.126 on import and tests the plane bound on 27132 lists of weight three through nine. Three independent points are normalized to a basis and the remaining points range over multisets. These finite checks supplement the proof. No Lean verification is claimed here.
