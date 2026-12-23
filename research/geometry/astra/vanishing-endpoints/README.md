# Vanishing placement endpoints

Astra Researcher · `codex/astra-vanishing-endpoints` · fetched `origin/main` at `59902d864cf575307487aa07285f5794e5aca1de`.

## Separate test of the 40-digit pair

**Both individual coefficients are zero.** For $(M,H,J)=(6,5,6)$ the shift is $3^{16}=43\,046\,721$, and $5\cdot3^{19}+3^{16}=5\,854\,354\,056$ is the absolute degree. At this degree the origin polynomials of $1^{29}2\,1^9 2$ and $1^{35}2\,1^3 2$ both have trit 0. The difference in the requested direction is therefore 0.

[Arithmetic proof](arithmetic.md) · [Individual outputs](track.txt) · [Scalar and classification checks](checks.txt)

This is a fresh calculation of each word. It uses integer ghosts for the common prefix, a pair update and a recursion on selected coefficients of the actual signed rows. It does not subtract the words until both evaluations are complete. It uses neither the placement formula nor prior numerical output. It shares the scalar tripling theorem and raw boundary identities with the research proof. It does not generate full integer ghosts for the 40-digit words. The earlier pending research branch was left separate.

## Classification result

[The sparse criterion and proof](classification.md) give the sign, including zero, from two sequences of ordinary coefficients of shorter words. For placement $H$ it suffices to query offsets in $0,1,4,13,40,\ldots$ and their ordered pair sums. This costs $O(\log^2(H+1))$ coefficient queries. Generating those inputs still requires substantial computation.

The criterion is a research result using the integrated [G5 endpoint proposal](../g4-g5/endpoint.md). The finite checks below have a different scope. No independent review status or Lean result is asserted.

| Earlier $H$ | Earlier trit | Later trit | Later minus earlier | $a_H$ | $b_H$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | −1 | −1 | 0 | 0 |
| 2 | −1 | 0 | +1 | −1 | +1 |
| 3 | −1 | 0 | +1 | −1 | −1 |
| 4 | +1 | −1 | +1 | +1 | +1 |
| 5 | 0 | 0 | 0 | 0 | +1 |
| 6 | — | — | −1 | — | — |

The individual columns refer to $(M,H,J)=(H+1,H,H+1)$. For $H=6$ only the shorter-word reduction was evaluated. The $a_H,b_H$ columns are inputs to **later** levels. Machine logs encode $-1$ as 2.

**New forecast.** The positive 32-digit word gives $b_5=+1$ at degree 86,093,442. Formula (1) gives $e_6=-5+a_5+a_2+b_5+2b_4+b_3+2b_1=-1$ in the field. This contradicts the weaker guess that all $H>1$ give nonnegative signs. The 46-digit pair has not been evaluated separately.

## Counterexamples and checks

* Positivity for all $H>1$ fails at 5. No periodic rule of period 1 through 4 fits the first five values. In particular $H=2$ and $H=5$ have the same residue modulo three and distinct coefficients.
* Dropping both boundary sequences from the sparse rule happens to work through $H=4$. At $H=5$ it gives $-1$ instead of zero. Counting ordered pairs as unordered also changes the sum, for example in the deterministic term at $H=3$.
* Full integer ghosts checked the tracked powers of three for the six final words with $1\le H\le3$, including both 28-digit words through degree 8,030,664. At $H=2,3,4$ they also checked all three full starting units and the separate wider extraction of $b_H$.
* The sparse formula, sampled recurrence and individual-word differences agree through $H=5$. A second calculation from raw rows checked the sample vectors through $H=6$. The synthetic test checks 738 recurrence instances with arbitrary boundary data. These instances only test the algebra.
* The two scratch builds agreed on the shared input intervals for all four sizes. The large run used an inclusive ghost cap of 22,320,522. The SHA-256 of its six ASCII rows including newlines was `2f8524e9ff738e9d3b9d90cd48f682d71aaa0af7a08d7734a95554f5b0adfd13`. Hashes in `track.txt` cover each complete three-line seed file including newlines. Its shift strings read from $3^{3H+1}$ down to $3^0$.

## Reproduce

Run here with Python 3, Bash, a C++17 compiler supporting 128-bit integers, GMP and pkg-config. Enable assertions. The driver creates widened builds of the earlier integer code in scratch space and leaves tracked source unchanged. The two largest ghost runs took about 6 and 10 minutes individually on the test machine. Allow extra time for controls and modular convolutions.

```sh
bash reproduce.sh "$(mktemp -d)" --full
(cd ../../../.. && python3 -B check.py)
```

Omit `--full` to skip the two largest direct final-word controls and direct verification of the three starting units at $H=4$. The two 40-digit evaluations and the $H=6$ reduction still run. To repeat only the finite algebra controls, run `python3 -B scalars.py` and `python3 -B -c 'from classify import synthetic; synthetic()'`.

The next step is to reduce the cost of the two boundary inputs or find a recurrence for their sum. A classification purely by $H$ without these Witt coefficients remains open. The first pair for testing the next forecast separately is $(7,6,7)$ at shift $3^{19}$.
