# Can another block cancel the Chapter 18 record?

**Witt Carry Atlas · 27 December 2026 · Research proof and finite censuses**

No block improved the record in the searches below. There is also an all-length obstruction. **Two specific starting words suffice to force a common block to be a power of `2211`.** Such powers preserve the decisive coefficient. A longer block tailored to a single seed remains possible.

The analysis uses the [Chapter 18 roadmap](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/ROADMAP.md), [sparse support](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/support/README.md), [two-unit response windows](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/realize/README.md#two-unit-steps), [contact graph](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/contact13/README.md) and [transfer](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/contact11/README.md) at `baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75`. It builds on the [six-pair calculation](ancestry/README.md) and the [repeated block in cycle 15](https://github.com/berXpert/witt-carry-atlas/blob/42fbe51b15cd573f9f7675d1b48250d24b95b954/research/chapter18/contact15/README.md). The [cycle 16 recurrence](../contact16/README.md) and [cycle 17 scalar test](../contact17/README.md) establish preservation in their respective domains. Here the main question is the converse for two specific starting words.

## 1. The test and its outcome

Write $M=3^j$ at unit level $j$. A word has $2j+1$ digits, each 1 or 2. Set $n=M/729$ and let $C$ be the graph numerator multiplied by $\epsilon$ and divided by $t^{15M}$. Matching the earlier record requires silence at negative offsets, then zero through $51n-1$. Equality means $C_{51n}\ne0$. A strict improvement requires $C_{51n}=0$ as well. In the transfer convention the residual trit is the negative of the first nonzero C coefficient. Throughout this note $T$ is the Frobenius operator. In cycles 16 and 17 the same letter denotes a power of the word parameter.

The 28 starting records are the 4, 12 and 12 known at levels 8, 9 and 10. Write each as a prefix followed by $S=$ `112112121222`, exchanging 1 and 2 for naming when necessary. For an inserted block of $k$ pairs the target is multiplied by $3^k$. All tests used the actual word responses. In a reversed orientation both block and suffix are exchanged.

| Inserted digits | Aligned trials | Sparse silent | Exact matches | Strict gains |
|---:|---:|---:|---:|---:|
| 2 | 112 | 0 | 0 | 0 |
| 4 | 448 | 28 | 28 | 0 |
| 6 | 1,792 | 56 | 0 | 0 |
| 8 | 7,168 | 196 | 28 | 0 |
| 10 | 28,672 | 784 | 0 | 0 |
| 12 | 114,688 | 1,932 | 28 | 0 |
| **Total** | **152,880** | **2,996** | **84** | **0** |

Every aligned equality came from a power of `2211` and had $C_{51n}=1$ at its new scale. The closest nonpower reached just $28/51$ of its required **offset**. This fraction does not measure the ratio $J/d$.

For example the two six-digit blocks `212121` and `212221` both preserve sparse silence for every starting word. On `2111121` followed by S they reach 20412, well short of 37179. The first failure occurs before the record coefficient. This is why checking just that coefficient would give a misleading answer.

Two controls widened the search.

- Changing the two variable digits in $(1i)(21)(1j)(12)(12)(22)$ to any of the three alternatives added 458,640 trials. Of these, 8,316 were silent and none matched or improved the record.
- Allowing the cut anywhere, including both ends and between the digits of a pair, gave 3,144,960 trials. Of these, 62,469 were silent, 288 matched and none improved. The 288 count insertion operations and include the aligned matches. Distinct operations can produce the same word. For example, prepending `21` to `11121112112121222` produces one of the earlier deletion matches.

These searches overlap. Counts must not be added to estimate the number of distinct words.

## 2. A common block is forced at every length

**Theorem, conditional on the chapter's response windows.** Start with

- `122211211` followed by S,
- `211112122` followed by the exchanged S.

Use the same normalized unit block of any even length immediately before the suffix, exchanging digits on the second word. If both resulting words are ties with every graph comparison below their respective record offsets zero, that block is $(2211)^h$ for some $h\ge0$. Thus no one block can improve both, or all 28. The same necessity holds if one common choice of the two suffix digits i and j above is used.

### The row and its valuation

At scale $m$, strip $t^{2m},t^{4m}$ from the responses and write the resulting series as $x+P,\beta+Q$. Both tails have order at least $2m/3$ and $x=\pm1$. Center them as $p=t^{-m}P,q=t^{-m}Q$. Use $T f(t)=f(t^3)$. Negating both responses and the appended digits is equivariant for these updates. For the second word use the negative of its actual prefix responses. Both prefixes then have $m=81,x=-1,\beta=1$.

For digits a,b set $z=\beta-a$, $c=ax$, $e=bz$ and $W=Q+cP$. Then

$$
\binom{p'}{q'}=
N\binom p q+\binom{(a-bz^2)t^{-m}}0+\binom{E_A}{E_B},\qquad
N=\begin{pmatrix}T+c(1+e)&e\\ cT&T\end{pmatrix}.
$$

At the final scale M, with trigger $s\ne0$, the graph row is $(-x+sT,s+xT)$ plus the separate term $t^{-M}$. This agrees with C below $M/3$.

Pull a row $(U,V)$ back one pair by multiplying on the right by N. Let $\nu$ be T-adic order, with $\nu(0)=\infty$. The common power of T after the multiplication is exactly

$$
\min(\nu U,1+\nu V).
$$

Indeed the leading linear map on $(U,TV)$ has determinant $c\ne0$. Hence a step adds at most one common factor of T. At an earlier cut the sum of its level and the row valuation cannot exceed that sum at a later cut.

With $k$ inserted pairs write the full row at the initial cut as $T^d(U,V)$, where $(U,V)$ is now primitive. For the six fixed pairs, direct row multiplication gives the following possibilities, verified by `theorem.py` for both signs and all four suffix choices.

| Second trit entering the suffix | Result |
|---:|---|
| 2 | Final trigger zero, excluded |
| 0 | Common valuation 2, giving $d\le k+2$ |
| 1 | Row $T^4(T+x)^2(T,1+xT)$, giving $d\le k+4$ |

### Why the two words force the largest valuation

The following trits come from integer ghosts through degree 485. Each row is a centered coefficient list in the common orientation.

| Tail | −27 | −9 | −3 | −1 | 0 | 2 | 6 | 18 | 54 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| First p | 1 | 1 | 2 | 0 | 0 | 2 | 1 | 0 | 0 |
| Second p | 1 | 1 | 2 | 0 | 0 | 2 | 1 | 1 | 2 |
| First q | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 2 |
| Second q | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 2 |

All negative slots and both centered constants agree. They continue to agree under common updates. Injections depend only on the trits and digits. Relative to the initial T factor their offsets are at most −81, by the valuation rule. The errors start at positive offsets. Reading the primitive row at −3 and −9 therefore forces

$$
U_0=0,\qquad U_1=V_0\ne0.
$$

At offset $54\cdot3^d$ the two answers **must differ by $V_0$**, taking the second minus the first. Indeed, the difference at p index 54 is killed by $U_0$, and p index 18 contributes $U_1$. All other relevant differences vanish. The two error lists agree through this endpoint as shown below.

If $d\le k+3$, this disagreement occurs at most at $18\cdot81\cdot3^k$, strictly before the record at $51\cdot81\cdot3^k$. This is impossible for simultaneous survival. Thus $d=k+4$, the suffix is entered at trit 1, and every inserted step must gain one power of T.

### Endpoint check for the errors

For this argument the two boundary coefficients need to be **included**. The stripped update has first component
$A^3+t^{2m}(aA^4-bY^2)+t^{4m}A^5$ and second component $Y^3+bt^{4m}Y^4$, with $A=x+P$, $Y=z+W-aP^2$, modulo $t^{6m}$. Expanding gives

$$
E_A=t^{-m}(-aeP^2-bW^2)\quad\text{through }2m/3,
$$
$$
E_B=-aT(t^{-m}P^2)+bt^m z(z+W)\quad\text{through }2m.
$$

The omitted first-component terms have centered degree at least m. The discarded terms of the fourth power in the second component start strictly above the indicated endpoint. In the squares through degree $5m/3$, either factor needs degree at most m since the other starts at $2m/3$. Hence the supplied sparse slots and the centered constants determine these errors, including equality at the cutoff. Those data propagate by the linear update because errors have strictly positive order. At step i, counting from zero at the initial cut, any coefficient of degree h in the remaining first row satisfies $i+h\ge d$, and any in the second satisfies $i+1+h\ge d$. This proves the required equality of every transported error through $54\cdot3^d$. The proof never divides an arbitrary series by a Frobenius operator.

### The forced digits

Remove the common scalar factor $(T+x)^2$. In reverse order the normalized row starts at $(T,1+xT)$. Suppose it is $(uT,v+xT)$. After multiplication and removal of one T, its first constant is $c((1+e)u+v)$. This must vanish for the next gain, or at the very last step by $U_0=0$. The updated parameters are

$$
u'=u+a,\qquad v'=v+eu .
$$

Initially $u=v=1$ and the current second trit is $z=1$. Whenever $u=v=z$ is a unit, the condition forces $e=1$ and $b=z$. Choosing $a=-z$ gives $u'=0,v'=-z$, making continuation impossible. It also gives previous trit zero, so cannot finish at the required initial trit 1. Thus $a=z$, yielding $u'=v'=-z$ and previous trit $-z$. The reverse pairs alternate 11,22 and must end back at 1. Forward, the block is a power of `2211`.

The [earlier insertion calculation](#3-why-the-forced-block-cannot-improve-the-record) now excludes improvement. The theorem concerns a common signed block. In particular, the two actual cut prefixes used here have different digits, including after orientation. The proof uses their computed responses, without assuming symmetry of their initial ghosts. It does not yet rule out a block that works on one starting state and fails on the other.

## 3. Why the forced block cannot improve the record

For completeness, the elementary certificate in `insertion.py` verifies preservation beyond sparse silence. Write $K=(T+x)^2(T,1+xT)$. The row K pulled through `2211` gives $T^2K$ with zero injections. The negative comparison equations before S are

$$
A_h+x B_h-xA_{h-1}+A_{h-2}+B_{h-3}=b_h,
$$

where these are tail slots at $n-n/3^h$ with nonpositive indices zero, and the first five right sides are $(1,-x,1,0,0)$. This follows by multiplying the six matrices and adding their injections $-t^{-729n}+x t^{-243n}-t^{-81n}$, including the graph constant. The block therefore preserves the negative comparison.

For positive offsets strictly below $54n$, the squared tails have only the pairs of slots $(1,h)$. Put $\alpha_h=2/3-3^{-h}$ and $q(P)=(P_1^2,-P_1P_2,\ldots)$. The aligned errors at $m\alpha_h,3m\alpha_h$ respectively have trits

$$
d_A=-ae\,q(P)_h-b\,q(W)_h,\qquad
d_B=-a\,q(P)_h+e W_{h-1},\quad W_0=z .
$$

The six chronological pairs have weights $(-1,1),(-1,-1),(1,-1),(1,1),(-1,0),(0,0)$ on these errors. The inserted pairs under K have weights $(-1,-1),(1,1)$. Subtract the old suffix correction from the new suffix correction plus the block correction. For both x and all $3^5$ choices of the first five A slots, solving for B above, the result is $(0,0,0,0,2)$. The differences occur at $729n\alpha_h$. The first possible nonzero one is therefore $483n$, later than the scaled record $459n$. Equivalently,

$$
C_{\rm after}(t)-C_{\rm before}(t^9)=2t^{483n}+O(t^{483n+1}).
$$

Both trits entering S are preserved, so this iterates. Even changing i or j after repetitions cannot give a simultaneous gain on the two witnesses. The pairs at i and j have $z=0$. Changing b there affects only the square contribution at the first aligned offset. The first sparse slots $A_1,B_1$ are unchanged by `2211`, as the two changes to $B_1$ cancel. On both witnesses the first squared coefficients at i and j are 1, with weights giving $+i,-j$. Consequently the comparison there remains $1+i-j$ and forces $i=1,j=2$.

## 4. Complete all-unit censuses

| Level | Words | Ties | Silent | Runner-up offset | Maximum offset | Matches |
|---|---:|---:|---:|---:|---:|---:|
| 10 | 2,097,152 | 1,398,784 | 3,028 | 2,187 | 4,131 | 12 |
| 11 | 8,388,608 | 5,591,040 | 10,108 | 7,614 | 12,393 | 14 |
| 12 | 33,554,432 | 22,372,352 | 33,052 | 21,870 | 37,179 | 12 |
| 13 | 134,217,728 | 89,473,024 | 112,780 | 68,526 | 111,537 | 14 |
| 14 | 536,870,912 | 357,924,864 | 374,496 | 205,578 | 334,611 | 12 |

The level-ten rows agree with the earlier dense forward replay. At levels 12, 13 and 14 the set of maxima is exactly the image of the maxima two levels earlier under a single aligned insertion. All 52 champions at levels 11–14 were also checked with the fixed six-pair projection. This second calculation shares the ghost engine and pair identities. Neither check assumes a classification at future levels.

The observed maximum gives $J=27D+51n$, $d=1134D$ with $D=M/3$, hence $J/d=1102/45927$ for either prescribed continuation. Zeros in the seed, arbitrary digit substitutions, odd-length insertions and other transfer entrances are outside these results.

### How the larger census was computed

A C++ traversal enumerates the complete unit tree using the sparse slots. For each silent word the Python evaluator pulls the graph row backwards. At a candidate prefix level i, its two centered tails are read from integer ghosts through degree $5m+2m/3-1$ for $m=3^i$. Set E equal to the least of

- $i+\min(\nu U_i,\nu V_i)$ for the prefix row,
- $\ell+\nu U_{\ell+1}$ for first-component errors at each later step,
- $\ell+1+\nu V_{\ell+1}$ for second-component errors.

Then the available comparison is exact below $2\cdot3^{E-1}$. An error of larger weight cannot enter that range. At weight E only the sparse squares above are needed. The second-component list keeps its final shifted slot even when the square list has ended. If a row is unresolved, the evaluator moves to the next prefix with a larger certified cutoff. Skipping an unchanged cutoff makes no assumption about its coefficients. Every listed row resolved. The longest ghost prefixes were 17 digits with inclusive cutoff 37178.

### Prediction ledger

The first local freeze preceded the new searches. It predicted no strict gain, nonpower sparse survivors, the uniqueness of the common exact transport, and a level-12 maximum of 37179. The [second freeze](stage2.md) preceded level 13 and the unrestricted cut sweep through ten digits. It predicted exactly fourteen level-13 matches. The [third freeze](stage3.md) preceded level 14 and the twelve-digit unrestricted sweep. It predicted twelve level-14 matches, all inherited from level 12. These forecasts held. The original text and SHA-256 checksums are included for local integrity. They are not external timestamps.

## 5. Remaining question

A single-seed improvement at the aligned cut must evade the two-word obstruction. For the two displayed seeds a lower common valuation forces their comparisons to disagree by offset $54\cdot3^d$ or earlier. A tailored block would have to arrange the cancellation on just one side. The next useful test is to classify those lower-valuation rows on one chosen prefix, keeping the next coefficients beyond 54. Nothing here proves a global upper bound.

The main formalization targets are the exact valuation identity, the inclusive error estimates, the coefficient comparison at −3, −9 and 54, and the alternating reverse-step lemma. The accompanying scripts certify the finite computations. No Lean build or formal proof is claimed.


## Replay

Run from the repository root with Python 3.10+ and a POSIX shell.
The quick replay uses only the Python standard library and the committed
[cycle 12](../contact12/expected.txt), [cycle 13](../contact13/expected.txt)
and [cycle 14](../contact14/expected.txt) results.

~~~sh
sh research/chapter18/blocks/replay.sh
~~~

This checks the [two witnesses](algebra.txt), both 486-case identities,
the [28 starting words](seeds.txt), the 84 alternative suffixes and
the [ancestry comparison](ancestry/audit.txt), including the failed
longer-window [forecast](ancestry/predicted.txt).

For the full census, use C++17 and GMP as well. Allow several minutes.
The script runs in a temporary directory and checks the regenerated
tables against [the seven SHA-256 digests](rows.sha256). To retain the
tables, set `SAVE_ROWS` to a new absolute directory before running.

~~~sh
sh research/chapter18/blocks/replay.sh full
~~~

- [sparse.cpp](sparse.cpp) visits all unit words. [resolve.py](resolve.py)
  computes offsets using the [integer ghost driver](../../../exploration/fast_suffix.cpp).
  Each quiet table gives word, first offset, and normalized graph trit.
  The replay requires no unresolved rows.
- [aligned.cpp](aligned.cpp) tries all four choices of i and j.
  The alignment table gives pair count, original seed, normalized block,
  normalized ij, actual output word, offset and normalized graph trit.
  The original choice is 12.
- [allcuts.cpp](allcuts.cpp) tries every cut from zero to the seed length.
  Its table gives pair count, original seed, number of digits before the cut,
  actual block, output word, offset and normalized graph trit.
- Only silent outcomes are written. [audit.py](audit.py) checks the
  [summary](results.txt), the level-ten forward results, and equality
  of the leader sets under insertion two levels apart.
  [leaders.py](leaders.py) independently chooses the six-pair window for
  the 52 leaders at levels 11 through 14.
