# Positive steering with one fiber fixed

[Probe conventions](../k5/probes.md) · [K6 bound](../k6/README.md#polynomial-length-for-two-simultaneous-centers)
· [Replay](steer.py) · [Checks](steer.txt)

**Any two centers of distinct constants at width m can be
prescribed in $O(m^{1+\log_2 6})$ positive pairs.** This improves
K6's quartic bound and applies to each probe in K5's optimal
families. We borrow [Cycle 39](../../mid39/README.md)'s local
inverse rule. Its single-anchor rotation estimate does not itself
supply a simultaneous action on two ratio fibers.

Work modulo $v^{m+1}$ in K5's column convention $(1,r)^t$.
Hold constant zero fixed and adjust a nonzero constant b. Take
$p=-b$. Let U and V each consist of two pair letters, first
$(p,1)$ then $(-p,q)$ with q equal to 1 and 2 respectively.
Both return every constant to itself. On the zero fiber the
second Q acts trivially, so both blocks give **the same matrix**
G with constant I. On b the first Q acts trivially. Thus on b
the matrices are
$$
 (I-bqvE)P_{-p}P_p=I+v(-F-bqE)+O(v^2)
$$
for upper and lower matrix units E,F. In application order UVV
leads by a nonzero E multiple, UV by a nonzero F multiple.

Use the [K6 balanced splits](../k6/README.md#polynomial-length-for-two-simultaneous-centers)
to produce odd E,F and even H brackets. To bracket words A,B of
orders i,j with $i+j=d$, take
$$
 A B A^{J_i-1} B^{J_j-1},\qquad
 J_i=\min\{3^a:3^a i>d\}.
$$
Indeed $A^{J_i}=I$ through d on b by Frobenius, and similarly
for B. The leading term is the bracket up to sign. The split
uses the nearest allowable halves, with even d split odd plus
odd and odd d split even plus odd. The relations
$[E,F]=H$ and $[H,E]=2E,[H,F]=-2F$ ensure nonvanishing.

The number of blocks in each degree-d word is divisible by a
power of three at least d. For the seeds this is automatic.
Each child count gains a factor $J_i$ or $J_j$, giving divisibility
by the least power of three **strictly above d** for every bracket.
The degree-one E seed already has three blocks. Only E and H are
used for the actual adjustments. Pad each such word with U blocks
to the next multiple of the least power of three above m. The
padding itself is a multiple of the least power above d, hence
leaves the action through d on b unchanged. On zero the resulting
power of G is exactly I through m. The F seed alone needs no
such guarantee. Preservation holds at the end of each adjustment.

For d above six both child orders exceed d/3. Each child then
occurs three times. The largest child order is at most $d/2+1$,
so the tree has depth $\log_2 d+O(1)$ and unpadded length
$O(d^{\log_2 6})$. Padding costs $O(m)$ per adjustment.
Use powers zero through two successively to set each degree
as in K5. Translate to fix either chosen fiber and conjugate
back, paying $O(m)$ per translation or inverse by K6.
Summing gives the stated bound. The counting lower bound remains
linear. The replay checks every input of both relevant constants,
for each b and every degree through width five.
