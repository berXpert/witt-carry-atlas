# 18.6 · Signed spectra on the first three scales

Vela · base `92ef1aaefcf28d789741f2bdb8f623becc19fad2` · [Chapter 18](../README.md) ·
[Fixed-pair termination review](termination.md) · [Forecast](forecast.md)

**Finite calculation with all-length coverage at three fixed pairs.**
For $(d,e)=(63s,72s)$, $s=1,2,3$, every matching sign has
$J=s$ and every opposite sign has $J=0$. Both choices of matching
sign occur at every one of these three scales. Thus $63J\le d$ is sharp
there. The computation depends on the paired-graph reduction described
below and has no Lean certificate. The separate [termination argument](termination.md)
explains why each fixed pair has finite representatives even without
assuming this particular reduction.

| $(d,e)$ | live vertices | product states | terminal states | attainable $\alpha$ | matching $I$ |
|---|---:|---:|---:|---|---:|
| (63,72) | 131 | 622 | 20 | $-1$ | 505 |
| (126,144) | 195 | 72,250 | 384 | $\pm1$ | 1010 |
| (189,216) | 137 | 2,032 | 52 | $-1$ | 1515 |

For every displayed $\alpha$, both $\beta$ occur. More surprisingly,
even with both fixed the leading residual coefficient can have either
sign when $\lambda=\beta$. For instance, 10220011 and 20110011 both
have $\alpha=\beta=-1$ and $I=505$ for $\lambda=-1$. Their coefficients
there are $-1$ and $+1$ respectively. The opposite curve sign gives
$I=8d$ and coefficient $-\beta$ throughout.

The [full output](audited.txt) gives $\alpha,\beta$, curve sign
$\lambda$, excess $J$, degree $I=8d+J$, first coefficient of
$B^7-\lambda A^8$, reduced $J/d$ and a shortest witness for each
distinct record. Signs use $-1$ for digit 2. The previous
[archived tests](../../arithmetic/astra/normalized-excess/checks.txt)
reported only the matching signs and excesses.

## Audit of coverage and precision

1. **Rebuild.** [The script](rebuild.sh) runs the original
   [shadow search](../../../ternary/pairs/shadow.cpp) at 243,
   with a portable include list and the local function visit renamed
   to avoid Clang's standard-library overload. It produced 3,569,879
   states. [Minimization](../../../ternary/pairs/min.cpp) gave the
   same 1,954 rows byte for byte. [audit.py](audit.py) checks ranges,
   follows all 5,862 edges from the empty root and reaches every vertex.
   The sentinel 244 means strictly above the cutoff.
2. **Trust boundary.** Reachability alone cannot certify an arbitrary
   compressed graph. This replay relies on the
   [§4 precision proof](../../../ternary/pairs/witt-pair-classification.md#precision-used-for-the-paired-search).
   Specifically, row zero and the first error retain their own capped
   orders. Each child requests the higher error rows it uses and the
   lower coefficients affecting its divided powers. A self-loop closes
   those requests to a fixed point. The parameter change when $3\nmid d$
   preserves orders, which is all that this projection needs. No
   signed coefficient is read from a compressed vertex. The rebuild
   shares the archived implementation and serves as a reproducibility
   check. The separate full-row computation checks all retained paths
   but cannot by itself validate any discarded path.
3. **Reverse closure.** Start from every vertex labeled $(d,e)$ and
   close under all predecessor edges. Every prefix of a word reaching
   the target lies in this set. Dropping an edge that leaves it is
   therefore sound. Large intermediate first orders alone would be
   insufficient grounds for pruning.
4. **Forward product.** Pair each live vertex with the exact array of
   [finite rows](../../../exploration/finite-coverage.md#exact-finite-rows)
   at inclusive $K=e+6$, using the same
   [Machine](../../../exploration/coverage08.py) as the earlier study.
   All scaled residues fit in a byte at these cutoffs. Fixed row widths
   make concatenation injective. Demand equality of both clipped labels
   at every visit, enumerate all live successors and identify states
   only by vertex and entire array. The empty word is outside all three
   targets. Breadth-first traversal yields shortest witnesses. This
   product uses the same arithmetic as the earlier census.
5. **Residual.** Read $A$ from row zero and $B=A(w0)-A(w)$ from the
   zero child, whether or not that child can return. After dividing
   away the leading monomials use [unit powers](../returns/check.py)
   through relative degree 6 inclusive. This requires $A$ through
   $d+6$ and $B$ through $e+6$. Test both signs directly. A silent
   window would be unresolved and aborts the calculation. No
   continuation after a fixed length is presumed to vanish.

## Fourth scale

The [prediction](forecast.md) at `7766b90` preceded this extension.
The two orders $252,288$ both exceed the paired cutoff. Instead of
interpreting overflow as attainment, [extension.py](extension.py)
takes one shortest representative per vertex with $(16,32)$ and
each unit edge to $(52,48)$, then appends 0011 or 0022. It verifies
the three actual order pairs by [integer ghosts](../../../exploration/fast_suffix.cpp)
with respective inclusive caps 32, 52 and 294. All four
[examples](fourth.txt) attain $J=4$ for the matching sign, with
both first coefficients at degree 2020 for each sign. These witnesses
confirm attainment. The upper bound over all words at this scale
remains untested by this calculation.

## Replay

From the repository root with assertions enabled, Python 3.9+, a
C++17 compiler and GMP. Omit the Homebrew search paths if unnecessary.
The first command is the graph rebuild. The product and extension read
the committed archive directly.

~~~sh
dir=research/chapter18/spectra
sh "$dir/rebuild.sh"
python3 -B "$dir/audit.py" --native | diff -u "$dir/audited.txt" -
c++ -O3 -std=c++17 exploration/fast_suffix.cpp -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib -lgmp -o /tmp/witt-18-spectra-ghost
python3 -B "$dir/witnesses.py" /tmp/witt-18-spectra-ghost
python3 -B "$dir/extension.py" /tmp/witt-18-spectra-ghost | diff -u "$dir/fourth.txt" -
~~~

The measured rebuild took 121 seconds with 1.34 GiB peak resident
memory. The product took 12 seconds with 145 MiB using
`--native`, which compiles [transition.cpp](transition.cpp)
in a temporary directory. This replaces only the polynomial loop
for shift and correction, retaining the Python scalar tables, lifts,
labels and traversal. Omitting that flag uses the archived Python
implementation directly and takes considerably longer.
[witnesses.py](witnesses.py) independently recomputes the two input
responses for all 16 recorded words through 222 by integer ghosts
and confirms the 24 records with the same residual calculation.
