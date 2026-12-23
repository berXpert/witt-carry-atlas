"""Predict A− from three other coordinates, then compare the stored A−."""

import json
from pathlib import Path


def predict(plus, reg_plus, reg_minus, *, quadratic=True):
    a, b, x, y = plus % 3, 0, reg_plus % 3, reg_minus % 3
    if (a, x, y) != (2, 1, 0):
        raise ValueError("unexpected first trits")
    carries = [0]
    for n in range(1, 10):
        m = 3**n
        i, k, l = (z // m % 3 for z in (plus, reg_plus, reg_minus))
        j = (carries[-1] + 2*l) % 3
        total = carries[-1] + i*y + a*l - j*x - b*k
        if quadratic:
            total += m * (i*l - j*k)
        c, r = divmod(total, 3)
        if r:
            raise ArithmeticError(f"nonintegral carry at {n}")
        carries.append(c)
        a, b, x, y = a + m*i, b + m*j, x + m*k, y + m*l
        if quadratic and a*y - b*x != 3*m*c:
            raise ArithmeticError(f"determinant mismatch at {n+1}")
    return b, carries


def main():
    source = Path(__file__).resolve().parents[1] / "regulators" / "pari.json"
    heights, analytic = json.loads(source.read_text())
    inputs = analytic[0], *heights[-1]
    prediction, carries = predict(*inputs)
    control, _ = predict(*inputs, quadratic=False)
    observed = analytic[1] % 3**10
    if prediction != observed:
        raise ValueError("predicted minus coefficient disagrees with archived input")
    if control % 3**5 != observed % 3**5 or control % 3**6 == observed % 3**6:
        raise ValueError("unexpected control without quadratic correction")
    print("Carries at precisions 1 through 10:", *carries)
    print("Predicted and archived A- mod 59049:", prediction, observed)
    print("Without quadratic term vs archived A- mod 729:", control % 729, observed % 729)


if __name__ == "__main__":
    main()
