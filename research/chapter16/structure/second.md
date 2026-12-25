# Second-cut extension

Use the same argument as [the first cut](README.md) with precision
233 to retain probe five at offset 232. The replay reads all 81
four-digit inputs with arbitrary later digits set to zero. For each m
it includes a constant column, available by differencing probe three
on digit three, and all restrictions of the first five available probes
to digits three and four. Unavailable digits have no effect.

Here the window starts at m=127, with signed period 243, five lags
and final check at 374. The replay verifies stabilization of Q/x over
the first five terms there and checks the signed shift of D over the
same five terms. At m at least 132 the lag-six normalized loss 716 is
outside the window. The nonlinear loss before normalization is at least
$3^k+4(m-k)$ for each lag from one to five, exceeding $2m+233$.
For Q through degree 233 only lags one through four contribute.
Therefore both comparisons propagate by the first-cut argument. Each
probe column after a period is its negative plus a constant column,
which preserves rank.

Replay from this directory with assertions enabled.

```sh
g++ -std=c++17 -O3 second.cpp -lgmpxx -lgmp -o /tmp/second16
/tmp/second16
```

The retained length is 982. Multiply the ghost recursion by 729 and
reduce modulo 2187. Through degree 981 denominators j and a in the
binomial product have valuation at most six. Hence the explicit part
for m at least 15 may be replaced by its value at 15, since even
without scaling its difference has valuation at least three. The
coefficient of degree $3^m$ is set directly to the input digit.

## The exceptional residue and its repair

At m=4,5 the ranks are 4 and 7. From m=6 the first five probes
reach rank nine except at $m=359+243s$ for integers $s\ge0$, where
they reach eight. The first executable asserts the ranks and prints
the echelon basis at 359, including its empty pivot slot. Add the sum
of probe six over the fifth digit, with digits three and four fixed to
zero. This supplies the missing dimension. The extra replay checks
the new column against that basis and certifies its period.

```sh
g++ -std=c++17 -O3 sixth.cpp -lgmpxx -lgmp -o /tmp/sixth16
/tmp/second16 | /tmp/sixth16
```

To see why it works, take the difference from prefix 00 after summing
over digit five. Over the integers interpolate that digit z at 0,1,−1
by extracting the quadratic coefficient, i.e. half the second difference.
Modulo three this equals the negative of the sum. Thus up to sign
we track the mixed part involving z squared and at least one prefix
digit. By [16.3](../independence/README.md), after removing
$x^{2m+1}$ this has order at least 484, twice the fifth digit weight.
Reduction by $z^3=z$ is exact at the three chosen representatives.
All monomial loss bounds hold before reduction modulo three.

Remove this additional factor $x^{484}$ and retain 233 coefficients.
At m at least 142 the same five-lag recurrence applies. Indeed for
a factor $R_l-Q_l$ with $l=m-k$ the minimum loss is $2l+1$.
With positive reduced z-exponent a it is at least
$2l+1+242a-8$ by 16.3. Thus nonlinear terms producing the quadratic
part cost at least $3^k+4(m-k)+468$ for k through six: two linear
z factors pay at least 234 each, and a quadratic pays at least 476.
This exceeds $2m+717$. Larger k already exceed the window by the
ordinary normalized loss bound. In the linear term the extra shift
cancels, so lag six vanishes as well.

The second executable checks the mixed signed shift at m=137 through
141 and their translates by 243. It uses length 1486, still below
2187. Offset 716 in the original normalization becomes offset 232.
Since the constant is already available, the mixed relation propagates
the repair on the entire exceptional progression. This establishes
the proposed second-cut rank for all interior lengths.
