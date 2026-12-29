# Paper III companion · One line and one plane

[Paper III §§1–2](../papers/III.md) · [Sparse slots](../support/README.md) ·
[Earlier five-unit collision](../contact-class/k2/README.md) ·
[Replay](check.py) · [Census](expected.txt)

Base `e70fd5299ecf1e5c9f0e613d9e47e41635185231` · Calibration for the completed cycle SM1.
Finite research calculation in word coordinates. The formal component has separate scope.

**One trit is enough on a line. Two linear readings are necessary on the
plane.** The task is to reject an impossible observation or return the
normalized contact shared by every word realizing it. This tests whether
contact descends to a partial observation. We never assign a contact to
an impossible observation.

## SM1 results at seven units

[Exhaustive calculation](sm1/README.md) · [Independent derivation](review/README.md) · [Five-unit Lean model](formal/README.md)

From integrated `0953589edec0d7ade06e585cc1c466662b8148b5`, the first
coefficient pair gives different answers depending on the supplied signs.
The columns count distinct observations at each prefix of the three
pairs. The final column counts linear trits at the **first** prefix
where the joint question has an answer, including rejection throughout
that prefix's formal space.

| Signs | One pair | Two pairs | Three pairs | Earliest sufficient prefix | Linear trits |
|---|---:|---:|---:|---:|---:|
| Equal | 9 | 16 | 16 | 1 | 2 |
| Opposite | 4 | 8 | 8 | 2 | 4 |

For $(x,s)=(2,1)$, `1111112` and `1212122` both give $(0,1)$ at the
first pair. Their depths 396 and 402 give different excesses 234 and
240 at the same denominator 10206. No choice of decoder on these two
coordinates can recover the answer. In contrast, the entire plane occurs
at equal signs. Neither image has the five-unit missing-line pattern.

At two and three pairs the support size is prime to three. A nonzero
linear kernel would force the support to be a union of triples, so even
membership needs all coordinates. Asking for more precision changes
what has to be rejected. This explains why the number of required
readings can grow even when the number of reachable points stays fixed.

## Smallest example

Use the first scale allowed by Paper III, five ternary units, no initial
or interior zeros. Here $M=9$, $D=3$. Write $A=U(w)$ and $B=U(w0)-A$.
Supply the tie signs $x=A_{18}=2$, $s=B_{36}=1$. Set
$u=A_{24}$ and $v=B_{42}$ in the original parameter. Fix $u=1$.
Measure v before appending any suffix.

| v | All histories with this reading | Graph depth h | Final J/d |
|---|---|---:|---:|
| 0 | none | — | — |
| 1 | `11122`, `11222` | 126 | 4/189 |
| 2 | `12111` | 132 | 13/567 |

Three possible observations are necessary to display rejection and two
distinct attained contacts when the answer must be single valued. This
line attains that bound, with a genuine ambiguity of history at v = 1.
Zero readings cannot distinguish its three outcomes. Minimality concerns
the number of observations and the Paper III entrance, not all Witt models.
The slice was selected after examining the finite census.

## Release u and test the whole plane

Allow all nine formal pairs. They specify sparse jets
$A=2t^{18}+ut^{24}\bmod t^{25}$ and
$B=t^{36}+vt^{42}\bmod t^{43}$. Only these truncated jets are prescribed.
Realizability means existence of a five-unit word with these jets.
This is weaker than realizing a complete formal parent or solving Paper I's
lifting problem at arbitrary precision.

| u versus v | 0 | 1 | 2 |
|---|---|---|---|
| 0 | shallow | impossible | shallow |
| 1 | impossible | shallow | deep |
| 2 | deep | shallow | impossible |

Two predetermined affine readings separate the questions over $\mathbf F_3$.

1. **Membership.** Reject exactly when $u+v-1=0$.
2. **Contact.** On the remaining points, depth is 132 when $v-u-1=0$
   and 126 otherwise.

The census proves the first rule by exhaustion. For the second, the
Paper III graph representative is $H=g^7+g^5E+E^3$, with $g=A+B$ and
$E=B-A^2$. The sparse gap gives $E_{42}=v-u$ and $g_{18}=2$.
Hence $H_{126}=2^7+(v-u)^3=v-u-1$. This is the first possible term.
When it vanishes, the full word calculation through degree 132 gives
depth 132 in both reachable cases. The two supplied jets by themselves
do not specify the higher coefficients of arbitrary formal completions.

**Failed shortcut.** The graph coefficient alone confuses $(0,1)$ with
$(1,2)$ and $(2,0)$. It vanishes at all three. Only the last two occur.
Conversely $(0,0)$ and $(1,2)$ have the same membership reading and
different contacts. The joint labels have sizes 3, 4 and 2. Every
nonconstant affine form on the plane has fibers of size 3, so no decoder
of one such form can recover these labels. The two displayed forms have
independent linear parts. An unrestricted nonlinear trit can simply
encode the three outcomes. The lower bound concerns linear measurements
with arbitrary decoding and supplied signs.

## Independent contact check

For either $c=1,2$, append `0211022` then `00cc` to each selected word.
At the final word the orders are $(d,e)=(3402,3888)$ and
$J=\operatorname{ord}_t(B^7+cA^8)-27216$. Paper III predicts
$J=h-54$ for $h<144$. The replay reads the actual final Witt responses
and expands the binomial after removing its common power. The two
excesses are 72 and 78. Both graph and final tests use the same integer
ghost engine, with separate inputs and polynomial calculations.

The parent cutoff is inclusive 44, sufficient for $E^3$ through 132.
The final cutoff is inclusive 3966, enough for both unit series through
offset 78. All 32 parents are enumerated, including 24 ties and eight
with the supplied signs. Both endings are checked for all eight, even
where their parent readings agree. No extension beyond this census is
assumed.

Run from this directory with Python 3, C++17, GMP and pkg-config.

```sh
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" | diff -u expected.txt -
```

## Proposed first cycle SM1 · Does the separation persist?

The following is the original forecast frozen in `db75e387`. See the
[completed cycle](#sm1-results-at-seven-units) above.

Freeze the line and plane above as the calibration case. The first test
outside it is **all 128 seven-unit words**, no zeros, grouped by the four
sign pairs at ties. Keep $M=27$, $D=9$. Use the old two slots
$(A_{72},B_{126})$ first, then allow $(A_{78},B_{132})$, then
$(A_{80},B_{134})$. At each stage the formal domain is the entire
ternary coordinate space, including slots forced to zero by recurrence.

1. **Measurement.** Group words before reading contact. Record the first
   prefix of slot pairs on which depth is constant in every reachable
   fiber. Predict a collision with just the first pair. Preserve the
   lexicographically first witness or report exhaustive absence.
2. **Realizability.** Generate the image separately by the sparse pair
   recurrence and by integer ghosts. Compare sets and multiplicities.
   At the first pair test whether the missing set is an affine line
   for each sign. If false, publish the missing points.
3. **Contact.** Compute raw H below 432 from parents through degree 161.
   For $h<432$ compare $J=h-162$ with both transferred endings using
   the sign-specific suffix of III §2, $d=10206$, $e=11664$ and final
   inclusive cutoff 11933. Report any $h\ge432$ as censored, with
   $J\ge270$, never as an exact value.
4. **Decision.** If the joint label is single valued, minimize the number
   of fixed linear trits per sign by enumerating kernels. A kernel is
   allowed exactly when it contains no difference between differently
   labeled points. Otherwise return a conflicting pair before attempting
   compression. Record any censored class separately.

Deliver a forecast frozen before the seven-unit run, the two independent
parent enumerations, a reproducible table with witnesses and a short
comparison to the five-unit rule. Keep this separate from K14, D14 and
Cycle 48. No claim about arbitrary parameter changes, longer words or a
general cohomological formula follows from SM1.
