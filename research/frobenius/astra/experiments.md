# Exact tests, limitations and open questions

See the [argument](README.md) for the proof. The tables here record finite calculations. All orders refer to $s=t-1$. A trailing sign indicates the first nonzero coefficient, and a greater-than sign indicates an unresolved order at that cutoff.

## Results

| $k$ | $9q$ | $M$ | Excess | Sign | Computation |
|---:|---:|---:|---:|:---:|:---|
| 2 | 81 | 90 | 9 | + | direct, schoolbook |
| 5 | 2,187 | 2,214 | 27 | + | direct and sparse |
| 8 | 59,049 | 59,130 | 81 | + | direct and sparse |
| 11 | 1,594,323 | 1,594,566 | 243 | + | direct and sparse |
| 14 | 43,046,721 | 43,047,450 | 729 | + | sparse |
| 17 | 1,162,261,467 | 1,162,263,654 | 2,187 | + | sparse |
| 20 | 31,381,059,609 | 31,381,066,170 | 6,561 | + | sparse |
| 23 | 847,288,609,443 | 847,288,629,126 | 19,683 | + | sparse |
| 26 | 22,876,792,454,961 | 22,876,792,514,010 | 59,049 | + | sparse |

* [Direct log](direct.txt) records word, inclusive cutoff, $A,B,B-A^3$. For $k=11$ the first two orders are 354,294 and 1,062,882, both with negative sign. The driver independently computes the contact through $10q$ without assuming its order, sign or the all-ones recurrence.
* [Sparse log](sparse.txt) records fresh seeds and successive comparisons. This calculation uses (1) and (3) of the argument. Its evidence for the three-step lemma is independent of the lemma, conditional on the shorter polynomial comparisons. It does not construct full response polynomials at huge degrees.
* [Nearby log](nearby.txt) covers seven suffixes after $2k$ ones for $0\le k\le8$. All signed residual predictions in the note matched. The suffix `20` gave $6q$ with positive sign throughout. At suffix `00`, $k=0$, the table bounds the first order by $>20$. Repeating with cutoff 80 gives $24$ with positive sign. The small exceptional word `1112` falsifies the backward extension discussed in §5.
* For all 363 nonempty words of length at most five, the three signed orders at 1 agreed with the original driver's output at full polynomial precision. The original script also covers the empty word. On each step $k\to k+1$ for $1\le k\le7$, the sparse calculation agreed coefficient by coefficient with new direct ghosts throughout the retained windows.

## Methods and audit

[direct.cpp](direct.cpp) uses the invariant positive coordinates of $[1]+[1+s]+[1-s]$ plus the input tail. Lift the three terms as written. Coordinate zero vanishes in the field, so choose its output lift to be zero. At position $i$ with $Q=3^i$, the nonconstant input coefficients in $z=s^2$ are $2\binom{Q}{2d}$. The constant is 3 plus the balanced input tail $\sum_{j=1}^i3^j w_j$. The program strips factors of 3 from numerator and denominator in successive binomial ratios, tracks the valuation, and inverts only units. Five Newton iterations from the inverse modulo 3 suffice for 32 ternary digits.

Subtracting the preceding lifted output powers modulo $3Q$ gives a multiple of $Q$ at every coefficient, checked before division. A power reduced modulo $3^r$ cubes correctly modulo $3^{r+1}$. For each stored output this is exactly the precision increase at the next step. The `--seed` mode saves the last two positive entries of an all-ones computation without their constants. The regular mode appends two zero digits. All truncations are local at 1.

GMP multiplication uses the same packing idea as [fast_suffix.cpp](../../../exploration/fast_suffix.cpp). The trit count is limited to 25 interior digits, the inclusive cutoff to 2,000,000 in $s$. At most 1,000,001 products below $(3^{28})^2$ enter a coefficient, safely below $2^{128}$. The slot width is selected from 32, 64 and 128 bits using the actual lengths and modulus. Even the unreduced ghost accumulation is below $28\cdot3^{28}<2^{64}$. This addresses a limitation of simply removing the original 65,535 guard without checking packing and length assumptions. A direct $k=14$ run would exceed both new guards.

[sparse.py](sparse.py) removes only the initial powers, storing $u=x/s^{2q}$ and $v=y/s^{4q}$ in ordinary integer exponents. With fixed margin $D\le q/3$, retain degrees through $q+D$. The next pair through $3q+D$ is
$$
u'=u^3+s^{2q}(v^2-u^4),\qquad v'=v^3+(u')^2.
$$
In (1) the discarded terms after removing the baseline have order at least $4q$. Cubing unseen terms exceeds the new cutoff, and the shifted products need only the current window. Thus the precision is valid for arbitrarily many steps with fixed $D$. At the exceptional indices, the first degree $i$ of $v-u^2$ gives $M=8q+i$ and the opposite sign by (3). An empty window gives only $M>9q+D$. The formula is checked after the search. The largest run starts at $k=11$ with $D=59,049$ and needs the original ghosts only through 944,784. Higher excesses would require a larger margin or a new comparison.

[verify.py](verify.py) also implements the ordinary unreflected sum using schoolbook convolution in $s$, a fixed common modulus and small inputs. This independently certifies every finite seed used in the proof. The older [geometry script](../../../geometry/three_points.py) translates complete polynomials only. Its smaller tower cutoffs are local expansions. This distinction is essential since translating a truncated polynomial at zero can change even the constant term at 1.

## Reproduction

Run in this directory with Python 3, a C++17 compiler supporting 128-bit integers, and GMP. On Homebrew add `-I/opt/homebrew/include -L/opt/homebrew/lib` if needed. Leave assertions enabled.

~~~sh
python3 verify.py
c++ -O3 -std=c++17 direct.cpp -lgmp -o /tmp/astra-check
c++ -O3 -std=c++17 ../../../geometry/three_points.cpp -lgmp -o /tmp/astra-atlas
python3 verify.py /tmp/astra-check /tmp/astra-atlas
echo 00 80 | /tmp/astra-check
python3 -c 'for k in [0,1,2,5,8,11]: print("1"*(2*k)+"2",10*3**k)' | /tmp/astra-check
python3 sparse.py /tmp/astra-check
~~~

On this host the direct batch took about 2.5–3 minutes and the sparse batch about one minute. Timings depend on machine load.

## Failed shortcuts and next tests

1. A boundary-only argument loses the seed. In (4) the term from $x^5$ and the term from $-y^4$ affect different coordinates at the same normalized exponent $4/3$. Dropping just one changes the coefficient of $V'-U'$ when $d=2$. Likewise, replacing $B-A^3$ by the Atlas two-step difference $C-A^3$ tests another polynomial.
2. A fixed *relative* cutoff just above normalized order one is unstable because $L$ pulls an omitted exponent $1+\epsilon$ down to $1+\epsilon/3$. The sparse check keeps an absolute margin. A direct dense run at every subsequent index would increase the target degree roughly 27-fold per test.
3. The shared three-step mechanism depends on the signs and constant terms in (4). Arbitrary centered inputs need not enter the interval $1<d\le2$. Test single substitutions inside the ones prefix, grouping by the position where the carry stops. First check the two polynomial comparisons before inferring any recurrence.
4. The adjacent suffixes `12` and `00` have related orders. Compare their full residuals after cubing the `00` result and moving `12` one index forward. The order of their difference beyond the common leading term is open here. A separate target is the next term of $V'''$ beyond the lemma, where products of the correction with $U-1$ enter.
