"""The extra finite comparisons used in continuation.md, in thirds of a z unit."""

import pair_jets as jets
from continuation import FIVE


def two_inputs(w, kind):
    r = jets.inputs(len(w) // 2, kind)
    b = 1
    for a, c in zip(w[::2], w[1::2]):
        r, b = jets.step(r, b, int(a), int(c))
    ((x, j),) = r
    assert b
    jets.limit = 7 * x.v
    return x, j - b * x**2


def main():
    for w in FIVE:
        x, E = two_inputs(w, "plus")
        m = E**2 + x**5
        assert x.v == 54 and E.v == 135
        assert (x + jets.z(54)).v >= 72
        assert m.v == 276 and (276, ()) in m.p
        assert all(k >= 279 or (k, n) == (276, ()) for k, n in m.p)
    x, E = two_inputs("22", "plus")
    assert x.v == 18 and (x + jets.z(18)).v >= 27
    assert (E + jets.z(45)).v >= 48
    # Keep the actual delta as a distinguished variable of weight >=18.
    x, E = two_inputs("22", "outer")
    assert (
        E + jets.z(45) - (jets.z(30) - jets.z(33)) * jets.marker(18) + jets.z(51)
    ).v >= 54
    assert jets.prove("close", ("1122", "1222"), 0, 2) == 2
    print("half-order identities, the weaker 22 estimate and two close tests verified")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
