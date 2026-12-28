# C14.155 · Prediction before the fresh simultaneous-prime scan

Vela · `codex/vela-14-pairs20` · base `b07326cf07698c62ecdac07ba757fba690ab5d31`

The new sample uses all unordered eligible prime pairs $179\le b<c\le397$ with at least one eight-root prime. Include every choice of the two B roots. Keep the two [C14.151](../comparison19/README.md) denominators, marks and steps. The single numerator cutoff is 20 billion inclusive. This deliberately emphasizes root variation. All sampled primes are outside the earlier 47–167 interval.

For each history, forecast $C_nR_bR_c\sum_m 1/(\log p\log q)$ with the archived truncated baseline at that denominator. Define success as rank four on $(11,23,b,c)$ and count hits only when both quotients are prime, distinct, and larger than 397. Check hit uniqueness by numerator within denominator and by reduced fraction globally. Count overlapping trials with multiplicity. Evaluate the two signed errors $B,W$ from C14.151 within each of the subsets below, re-centering separately. The primary comparisons are all pairs and pairs with both ranks. Also remove 61 from the archived experiment and report its complement separately. No independence or significance threshold is assumed.

| Denominator | Pairs | Trials | Predicted total | Predicted full | Predicted full share |
|---:|---|---:|---:|---:|---:|
| 13 | All 46 | 131833 | 160.16 | 106.03 | 0.662019 |
| 13 | 39 mixed ranks | 117647 | 143.13 | 106.03 | 0.740785 |
| 13 | 40 with 16 roots | 91849 | 110.46 | 70.08 | 0.634398 |
| 13 | 6 with 64 roots | 39984 | 49.70 | 35.95 | 0.723412 |
| 103 | All 46 | 43929 | 57.27 | 37.92 | 0.662176 |
| 103 | 39 mixed ranks | 39202 | 51.18 | 37.92 | 0.740913 |
| 103 | 40 with 16 roots | 30605 | 39.49 | 25.06 | 0.634638 |
| 103 | 6 with 64 roots | 13324 | 17.77 | 12.86 | 0.723374 |

The [forecast](forecast.csv) has columns $n,b,c,r,s$, rank, number of root pairs at $(b,c)$, first numerator, step, number of trials and predicted count. The [GP script](forecast.gp) does no fresh residual primality tests. To replay from the repository root use

```sh
dir=research/chapter14/comparison20
gp -fq -s 512M "$dir/forecast.gp" | sed -n 's/^ROW,//p' | diff - "$dir/forecast.csv"
python3 "$dir/predict.py"
```
