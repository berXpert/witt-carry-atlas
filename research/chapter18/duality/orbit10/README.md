# D10 · Sparse fixed readings and a moment obstruction

[Forecast](prediction.md) at `ac32fd2` · [Verifier](verify.py) · [Transcript](expected.txt)

Base `e18d176a9795d5b173f2e6bf485c0738c338355a`,
branch `codex/vela-18-dual10`. Research arguments with finite checks.

Use [D9's fixed map problem](../orbit9/README.md#one-map-across-all-parents)
at exclusive relative cut 1305 from degree 2916. Read E modulo
cubes in the original word parameter. Given the D6 parent orbit,
predict the full child orbit or nontie for every supplied pair.
The decoder may use the given class. The forms must be common
to every class. Support is the union of their input positions.

* Without sign labels, six forms suffice on **122 positions**,
  down from 249. D9's counting bound still requires six forms.
* With sign labels, **five forms would need at least 12 positions**.
  Existence on the full prefix remains open.

## Six forms

Read [six.txt](six.txt) as in D9. Each integer gives one column
in low-first ternary digits. The verifier reconstructs all 3,872
inputs through the stationary zero count 967 and checks that each
key determines the required pair of suffix and zero class.

To find the weights, subtract each suffix's final row, reserve codes
0 and 1 for the two orientations, then work backwards from z = 256
to 14. Keep zero weights whenever the current row already separates.
Otherwise try the 729 columns at its first changed position, filtering
for distinct complementary codes avoiding later rows. Break ties by
testing the next thirteen earlier rows against those later codes,
retaining the last nonempty candidate list. Random tie breaking
(NumPy default generator, seed 62) gave this certificate. Repair
the three early pairs and solve for translations using four low
positions. Verification needs no search or randomness.

## The forced tail

Restrict to z = 14 through 257. Within each labeled suffix all
244 rows have the same parent. Subtract the z = 257 row and
retain the 324 varying columns. This can only reduce support.
There are 242 required answers, so a five-form map must have rank
five. The only allowed mergers are 251 with 252 and 254 with 255.
At least one must occur in each suffix since there are only 243 codes.

Choose one required merger per suffix (16 choices). All rows from
251 onward are supported on the last eight columns. For each of the
256 masks of these columns, project onto the mask and quotient by
the span of the four chosen differences. Discard any case identifying
unequal answers among the last seven rows within a suffix. This leaves
44 choice and mask combinations.

For each, take every pair with different answers in a suffix whose
tail difference vanishes in this quotient. Its earlier difference
must meet the remaining support. Apply [D9's exact hitting set
search](../orbit9/fixed.py) with the remaining budget up to eleven.
It branches on all positions of an unresolved pair. No branch
covers the comparisons before using the entire budget. Thus all
possible supports up to eleven are accounted for, including any
that might have omitted constant positions. There are 4,381
candidate cases counting merger choices.

## Completing the codes

For each case decide independently whether each suffix also merges
the other pair. Restrict rows to the eleven chosen positions.

1. With exactly one merger, remove one duplicate. The remaining
   243 images must exhaust the five-dimensional ternary space,
   whose sum is zero. Add the sum of these input rows to the
   required kernel alongside the chosen difference.
2. With both mergers, require both differences in the kernel.
   Remove one duplicate from each pair. Adjoin the negative sum
   of the remaining 242 inputs. Its image must be the missing code.

Let r be the rank of these eight kernel constraints, and let P be
the projection of row vectors modulo their span, implemented by
eliminating pivot coordinates. Every admissible measurement column
belongs to the image of P acting on columns, of dimension m = 11−r.
Discard m < 5.

Use just the completed row matrix Y of suffix zero. The Gram matrix
of all ternary five-vectors is zero modulo three, since each ordered
pair of distinct coordinates has every value 27 times and each
single coordinate has every value 81 times. Thus the five independent
measurement columns span a totally isotropic space for the form
with matrix YᵀY restricted to the m-dimensional space above. Its
rank s equals the rank of PᵀYᵀYP. In a basis starting with these
five columns the leading five-by-five block vanishes. The last
m−5 rows and last m−5 columns give the necessary bound

    s ≤ 2(m−5).

Every remaining case violates this bound. The argument uses only
the large parent classes, so small classes cannot repair the failure.
The same completion test applies to larger supports, where this
rank inequality alone can become vacuous.

## Replay

Run `bash replay.sh` here with C++17, GMP, pkg-config, Python 3 and
NumPy. With a saved D6 rows file run `python3 -B verify.py FILE`
and compare to the transcript. The input reduction and prediction
labels rely on D6–D9. The finite checks are separate from Lean.
