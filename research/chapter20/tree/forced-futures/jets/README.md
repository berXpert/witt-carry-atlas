# A determinant that cannot recover

This is a result for the signed polynomial recurrence in Chapter 20. The interpretation as an arithmetic count assumes the earlier all-index pair lemma. It does not bound all failures of 35. No Lean statement is claimed.

## The deletion test holds at every step

Let the primitive column be p=(P,Q) with P(0)=1 and Q(0)=0, and let the companion be w=(C,D). Start with the two identity columns and label b=1. For a sign pair a,c use h=b−a, v=(1,h)ᵀ, f=(a−ch²,ch), and M=I+zvf, all in characteristic three. The next label is h, p′=Mp/g and w′=M(−1)w. As fv=a, the determinant is 1+az. The adjugate identity forces the normalized common divisor g to be either 1 or 1+az. The latter occurs exactly when p(−a) lies on v.

The endpoint observation in the independent handoff strengthens to a pathwise identity. Put Δ=P(−1)D−Q(−1)C. Then

    Δ′ = Δ                       if g=1+az,
    Δ′ = (1−a)Δ                  otherwise.

Indeed take the determinant of columns p′ and M(z)w before evaluating at −1. Cancel g as a polynomial first. Initially Δ=1. At a primitive return Q=0 with D nonzero we have Δ=D. Thus **every pair with a=1 must delete**, including those after an earlier deletion. Moreover D at any such return equals (−1) to the number of a=2 pairs without deletion. This sign rule is specific to the constant-one normalization.

The independent polynomial control guard.py keeps the original tie and nonzero companion tests. At nine pairs 59,080 words pass those tests, 4,824 still have Δ nonzero and all 586 endpoints with Q=0 and bD nonzero remain. This checks the recurrence only.

## Quadratic jets

Keep the label, companion line and three jets at −1, +1 and infinity. These are places of the polynomial parameter z, distinct from the original Witt places. Each jet stores a projective line and one or two further coefficients of a normalized local series. At a finite place z₀ multiply by M(z₀+u). At infinity use u=1/z and multiply the reversed column by vf+uI. The degree increment before deletion is one precisely when f is nonzero on the leading line. Otherwise the constant term vanishes in the infinity chart. The loss of a constant term is always simple in these local matrices by the determinant and primitiveness. Drop that coefficient, normalize the first nonzero component and allow all three possible next coefficients at the released order. The second Taylor coefficient represents half the second derivative. Invertible scalar series do not change these jets.

Discard transitions with a=1 and no deletion. Retain the independent companion and exclude its annihilation. The algorithm relaxes the tie constraint and maximizes successor potential over the allowed local completions separately for each pair. For degree change k and weight t, the inequality at each state i is

    Σ_pairs t^k max_allowed X_successor < r X_i.

Each actual path is covered by the relaxation, and the degree weights telescope to one on returns. Positivity bounds their count by O(r^n) for n sign pairs. No simultaneous realization of independently relaxed choices is assumed.

| Local order | Reachable states | t | Strict pair bound | Strict base-three exponent per digit |
|---|---:|---:|---:|---:|
| Linear | 15,552 | 0.84 | 2.5329 | 0.423 |
| Quadratic | 419,904 | 0.72 | 2.4362 | 0.40526 |

Both rows use the stronger determinant guard. Relative to the earlier unguarded linear upper bound of 0.481911, the gain therefore includes two separate improvements. This is an upper bound, not an assertion that two derivatives determine the entire trajectory. The floating iterations only propose the vector. Each final inequality uses positive integers with entries at most 10¹⁰. The largest scaled sum is bounded by 4·10⁴·10¹⁰·10⁴, within signed 64-bit range. The fourth output column is 100t and the fifth is 10000r. Exact integer powers in guard.py check both exponent conversions.

## Reproduction

Run in this directory with assertions enabled.

```sh
python3 guard.py
g++ -O3 -std=c++17 second.cpp -o /tmp/atlas-second
/tmp/atlas-second
```

A next control is to compare selective retention of higher coefficients at −1 with retention at infinity, since the mandatory deletions consume precision specifically at −1.
