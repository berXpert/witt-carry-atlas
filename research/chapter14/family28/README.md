# C14.188 · Adaptive comparison and composite quotients

Vela · cycle 28 task 3 · `codex/vela-14-cycle28` · fetched base `54925582d562a06b2474e0a44769c3cd4b6b6f57`

**Four remaining primes gave 28 successful certificates in the planned sample and 10 in the separate replication.** These fractions have composite remaining product and include examples with both sides composite. The final entry was zero in 11 and 4 other cases respectively. The accepted quartet itself therefore cannot decide these rows.

## Review of the supplied handoff

The zip `C14.70-replay(1).zip` (SHA-256 `226d9176bf97dfdeccc66eda661ec190a74d5d2440f27114ca5035d224b7aa6d`) contained the same note as `C14.70-review.md` (SHA-256 `883b0e509828901eaedc2edf0cb192437c5011bcf0a3bb9e6bb0fe0297efb540`). After inspecting both scripts we ran `python3 -IB sieve.py` and `python3 -IB label.py /path/to/atlas` from the extracted files. The concatenated output matched `results.txt`. All 781 archived matrices matched the repository. The project replays below use repository inputs independently of the attachment.

* The [archive check](report.txt) recovers 19 prescribed matches and 231 adaptive successes among 353 balanced rows, including 13 zero leading triples. Dropping the last prime per side on all splits gives 35 and 494 successes respectively. The 494 were already known from full rank. These numbers concern recovery of existing labels.
* [C14.186](../rank28/README.md) gives the exact adaptive cost and the transfer to weighted root choices. The ratio 13 compares accepted mass in that model. Neither runtime nor a density ratio on sifted fractions follows.
* [C14.187](../comparison28/README.md) independently encloses the sieve threshold. The low-band result is conditional on the stated inputs. The 11 remaining factors exclude the enlarged invertible restriction. The original high bands need a different bound.
* [C14.189](../formal28/README.md) checks the local algebra in Lean. No analytic or arithmetic existence claim is inferred from the formal checks.

## Population and replays

The [plan](PLAN.md) was committed at `5494128` before scoring. We used $13X<m\le14X$, $X<n\le2X$, coprime, $6\mid m$, $m\equiv4n\bmod121$, $m\equiv5n\bmod23$, with simple marks. Use all unit classes modulo 12 for $X=4000$ and $n\equiv1\bmod36$ for $X=64000$. Keep a positive even simple window of divisors in $[37,997]$ and require its restriction with the two marks to be invertible. Count each fraction once.

**Overlap.** Both heights are disjoint from cycles 23–26. After scoring we found all 255 smaller-box inputs in [cycle 22](../family22/PLAN.md), with 13 scored under both window rules. We retain the frozen endpoint and report the heights separately. We froze a [supplement](SUPPLEMENT.md) at `fa57c09` before testing $X=128000$, $n\equiv1\bmod360$. This replication is excluded from the planned total.

The [GP scan](panel.gp) extends [C14.168](../family23/panel.gp) by storing the Schur matrix on **all** remaining primes in A then B order, increasing within each side. GP checks primality, rank, section deletions and products. [Python](check.py) reverses the enumeration, verifies products, computes an alternating scaling, and compares full elimination with the adaptive reading both in that scaling and via a right kernel generator in the raw basis. It checks all row counts and the cycle 22 overlap.

| X | Eligible | Scored | Quartet available | Both deletions remain | Fixed | Adaptive | Fixed then full pass | Adaptive then full pass |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4000 | 255 | 43 | 37 | 11 | 1 | 8 | 1 | 5 |
| 64000 | 5234 | 891 | 683 | 271 | 16 | 171 | 9 | 86 |
| Planned | 5489 | 934 | 720 | 282 | 17 | 179 | 10 | 91 |
| 128000 separately | 2199 | 381 | 292 | 137 | 7 | 85 | 3 | 40 |

Use the two smallest active primes per side, with activity defined by exponent nonzero modulo three. There were no repeated residual factors or unresolved computations. Of 934 planned rows, 214 lacked a quartet. On 438 more, selecting it exhausted one side's active primes. Both tests rejected every such quartet as required by the section relations. The corresponding supplemental counts are 89 and 155. Tests on the remaining rows compare the fixed C14.183 matching with any invertible quartet. A full pass here requires the quartet **and** the remaining section quotient to be invertible. These counts omit successes achievable through different choices.

## What happens after acceptance

Eliminate the quartet, delete the largest remaining active prime per side and compare the corrected rank with full elimination. Write $r$ for the number of distinct primes after the quartet but before deletion.

| r | Planned accepted | Planned full pass | Supplemental accepted | Supplemental full pass |
|---|---:|---:|---:|---:|
| 2 | 57 | 57 | 28 | 28 |
| 3 | 58 | 0 | 33 | 0 |
| 4 | 39 | 28 | 14 | 10 |
| 5 | 17 | 0 | 6 | 0 |
| 6 | 8 | 6 | 3 | 2 |
| 7 | 0 | 0 | 1 | 0 |

At $r=4$ the corrected plane has one upper entry. In splits $1+3,2+2,3+1$ the respective pass counts among accepted rows were $7/11,15/19,6/9$ and $2/2,3/5,5/7$. The balanced cases require neither quotient to be prime. A zero entry or an odd residual order rules out this certificate only. These finite samples have fixed windows and no growing-band condition.

* Planned [ledger](panel.txt), [summary](report.txt) and [scored rows](detail.csv).
* Separate [ledger](extra.txt), [summary](extra-report.txt) and [scored rows](extra-detail.csv).

In the CSV files `full_rank` is the obstruction rank including the marks and window. `nullity` is the deficiency after the section deletions. `tail_rank` is measured after eliminating the quartet, and `entry` is recorded at $r=4$ after acceptance. A dash indicates an inapplicable test. For a full replay with PARI/GP 2.19.1 and Python 3.9+ from the repository root run `sh research/chapter14/family28/check.sh "$(command -v gp)"`.

## A shorter occurrence filter

On the low-band subfamily of C14.187 only, $k=r-2$ lies in $[0,9]$. For target $t\in\{2,4,6,8\}$ let $D_t$ be the nonnegative indicator of invertibility on the first $t$ coordinates of the section quotient, zero when $k<t$. Use a fixed deletion and ordering. Put $b=10-t$. Then

$$
 b\sum_{k=t} D_t=\sum_{j=0}^{b-1}\sum_{\text{fractions}}D_t\cos(2\pi j(k-t)/b).
$$

Orthogonality leaves exactly $k=t$ since $0\le k-t<b$ on the contributing range. This verifies the suggested moduli 8 and 6, and gives 4 and 2 at the higher targets. These are the smallest moduli isolating each target by range and zero extension alone, since $k=t+b'$ is still possible for every smaller positive $b'$. A positive sum at $t=2$ along unbounded heights would suffice under the existing comparisons. Its positivity for the actual octic factors remains open.
