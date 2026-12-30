# Preflight for twelve placements at level thirteen

Vela coordination · base `d8274db691c6d17c6173d467377c583c0135b37d`.

[Forecast](forecast.py) · [Frozen values](predictions.txt) ·
[Cycle one rule](../census12/README.md#two-residue-classes) ·
[Arithmetic of the direct engine](../../geometry/astra/two-run-excess/replay.md#how-the-direct-calculation-works)

At $k=13$ use center one, 28 input digits and an inclusive cap
$L=8\cdot3^{13}=12,754,584$. The forecasts use the first derivative
recurrence and the observed gap and ratio. The driver will receive
only the input word, center and cap. A missing survivor is inconclusive.

## Capacity audit before computing coefficients

For this run change only the cap constant in a temporary build of
[direct.cpp](../../geometry/astra/two-run-excess/direct.cpp). Leave the
historic program and index guard intact. Assertions must remain enabled.

* The final coordinate is 29, so every modulus is at most $3^{30}$.
  The ghost accumulator is below $31\cdot3^{30}<2^{53}$. For a
  positive index $i\le L<3^{15}$ its valuation is at most 14.
  The binomial product before reduction is below $3^{30}$ and the
  final scaled product below $3Q$ for ghost power $Q$. The Euclidean
  inverse uses moduli at most $3^{15}$.
* Compressed quotients off multiples of 81 are below 81. Other
  positive positions remain below $3^{15}$ and fit the 32-bit slots.
  Each short kernel contributes at most 64 products below $3^{28}$
  since its valuation class is at most 13. This fits 64 bits.
* The maximum bound for packing two factors is
  $(L+1)3^{60}<2^{119}$. Thus the existing automatic slot selection
  and 128-bit guard still apply. Each product is reduced before reuse.
* At one the memory calculation uses $N=L/2+1=6,377,293$.
  The 29 compressed rows hold at most $29(N+4\lceil N/81\rceil)$
  bytes of coefficient payload. A full 64-bit temporary takes about
  49 MiB, a 128-bit packing buffer about 98 MiB. These estimates exclude
  allocation overhead, retained vector capacity and GMP scratch space.
  On the 16 GiB host limit concurrency to at most three processes and
  monitor memory. The sequential replay needs one worker. Twelve raw
  outputs including newlines take 153,055,032 bytes on disk.

This audit only covers this cap and index, with the existing arithmetic.
