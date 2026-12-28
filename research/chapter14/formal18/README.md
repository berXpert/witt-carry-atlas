# C14.149 · Repeated forms in the size-twenty rectangle

Astra Lean · Cycle 18, task 4 · `codex/lean-14-repeat18` · reviewed base `58227246f24dc0c7c3be98a05bcb381645379144`

**Exactly four pairs of hidden coordinates pass the fixed projection test. No triple passes.** [Repeated.lean](Repeated.lean) proves the kernel formula and identifies the [C14.145 labels](../formal17/README.md) in the [C14.142 observation](../rank17/replay.txt).

## From supplied rows to coordinate forms

The first eight rows of the observed $20\times8$ matrix vanish. Let $B$ be the remaining twelve GP rows. The projection of the transpose kernel to the hidden coordinates is then $\ker B^t$. Set
$$
D=\operatorname{diag}(2,2,1,2,1,1,1,2,1,2,2,1).
$$
The row-normalized block is $DB$. The theorem `undo` proves that applying $D$ twice gives the identity. Theorem `normalized` checks both directions of
$$
B^tDw=0\quad\Longleftrightarrow\quad
w=(x,y,z,-x-y,-x-z,-y-z,-x-y-z,-x,-y,-z,-x-y-z,u),
$$
where $x,y,z,u$ are the entries at positions 1, 2, 3 and 12 of $w$ (one-based). Thus the raw coordinates are $Dw$.

After negating normalized positions 4 through 11, `label_map` gives the evaluations in the exact order of `Weighted.labels false` from C14.145. The last coordinate at 195997 is independent. Each repeated direction has two distinct prime labels.

| Direction | Hidden positions | Primes | Second value divided by first as a form, GP signs |
|---|---|---|---:|
| 100 | 1, 8 | 349, 26293 | 2 |
| 010 | 2, 9 | 5783, 26893 | 1 |
| 001 | 3, 10 | 91393, 19391 | 1 |
| 111 | 7, 11 | 11593, 96457 | 2 |

The entries in the last column are proportionality constants for all parameter values, including zeros. The indices in Lean start at zero.

## Fixed projection criterion

For an omitted set $O$, test $v_iw_j=v_jw_i$ for every $i,j\in O$ and every pair $v,w\in\ker B^t$. These are all two-row minors of the projected space. The theorem `repeated` checks proportionality within each class. Between classes, `separate` finds two parameter basis vectors giving a nonzero minor. Therefore `fixed_test` says the projection has rank at most one exactly when $O$ lies in a single class. Theorem `at_most_two` bounds every duplicate-free omission list and `leave_pair` exhibits the first pair.

## What remains external

The [C14.126 completion game](../rank13/README.md) turns the test into a fixed cost of ten additional queries. Querying 195997 first permits the [C14.145 strategy](../formal17/README.md#quotient-and-strategy) of leaving five labels on a maximizing line. Its worst-case cost of seven uses the external reply-to-quotient argument and lower bound. The model permits all compatible alternating completions and reads one coordinate column on all rows. Sign changes preserve the model, while mixing columns can change the allowed queries.

GP supplies the prime certificates, support, valid omissions, adjusted lifts, Schur reduction and actual matrix ranks. The game costs describe the initial information. The realized Schur rank is 18 and the full obstruction rank is 22. Under the external C14.71 comparison the Selmer dimension is four, leaving rational rank between two and four.

## Replay

From the repository root with PARI/GP 2.19.1 (512 MB stack), Python 3.9.6 and Lean 4.30.0 run

```sh
sh research/chapter14/formal18/check.sh /tmp/witt14gp/gp
```

Replace the GP path as needed, or use `--lean` for the formal checks alone. The full replay checks both omission certificates and the archived matrices. [compare.py](compare.py) compares all eight zero rows and the twelve indexed source rows with the GP transcript. Transcription and the parser remain outside Lean. All three Lean files passed with warnings as errors. The seven new axiom reports used only subsets of `propext`, `Classical.choice` and `Quot.sound`. No discovery scan or Fourier input enters this check.
