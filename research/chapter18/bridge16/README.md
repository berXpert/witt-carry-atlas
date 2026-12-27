# Testing the inner coefficient

Base `42fbe51b15cd573f9f7675d1b48250d24b95b954` · [Finite check](inner.py) · [Rows](expected.txt)

The [Lean equivalence](../formal16/README.md) for the specific
matching word reduces its first visible coefficient to one on
the fifteen-unit stem. We evaluated that hypothesis outside Lean
and tested the related [eight endpoint words](../cost16/README.md)
with zero and one leading zero. Write $P=A^2$ and
$Q=kP^2-k(B-kP)^2$ immediately before the final four units k.
The first noncube term of Q is $t^{22846}$ for all eight
unprefixed inputs. With one leading zero it moves to $t^{22600}$.
Thus even for the Lean example the matching hypothesis cannot be
asserted for every zero count. The corresponding degrees in the
specialized final comparison are 101578 and 101332.

Integer ghosts give A and B through 15307. Both P and B vanish
below 8748, so the products are exact below 24056. Four-byte
slots suffice since each convolution coefficient is at most
$4\cdot15308$. Ghost packing uses at most 16 digits plus two
padding slots, with $2^{14}3^{38}<2^{128}$.
Rows list stem, k, first noncube degree and trit.

~~~sh
set -eo pipefail
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/ghost16
python3 -B inner.py /tmp/ghost16 | diff -u expected.txt -
~~~
