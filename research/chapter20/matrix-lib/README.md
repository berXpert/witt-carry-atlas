# wittmatrix

Multiply matrices described by **how their rows and columns are grouped**. The product stays usable. Query an entry, apply it to a vector, transpose it or multiply it again. The package needs Python 3.9+ and NumPy 1.23+.

Use the library when nearby records have a shared hierarchy, when observations repeat the same keys, or when [Chapter 20 words](../notes/Witt-tensor.md) define the rows. The savings depend on a compact rule for entries and a tractable sum over the shared index. An arbitrary dense array has no such guarantee.

[Worked examples](examples/demo.py) · [Benchmarks and derivation](RESULTS.md) · [Rank experiment](examples/ranks.py)

## Try the package

From this directory, install into your Python environment or run the examples directly with NumPy already installed.

~~~sh
python3 -m pip install .
python3 examples/demo.py
~~~

~~~sh
PYTHONPATH=. python3 -B examples/demo.py
python3 -B -m unittest discover -s tests
~~~

## Start with your own rows

A key of depth two is a pair of base-three digits, encoded by an integer from 0 to 8. Choose a hierarchy with a meaningful order, for example region and then district, with three choices per level. Keys 0 and 2 share their first digit. The size of a group can vary and some keys can be absent.

~~~python
from wittmatrix import Groups, Matrix

x = Groups([0, 0, 1, 4], depth=2)
y = Groups([0, 2, 2, 8, 4], depth=2)
z = Groups([1, 2, 3], depth=2)

a = Matrix(x, y, [1, 2, 3])
b = Matrix(y, z, [0, 1, 2])
c = a @ b
print(c.shape, c[0, 1])       # (4, 3) 24
print(c @ [2, -1, 3])          # [3 3 0 17]
print(c.plan())                # ('Profile', 'Diagonal', 'Profile')
~~~

The first matrix awards 1 to every pair, 2 more for the same region, and 3 more for the same district within that region. Omitting the profile tests full key equality. Coefficients can be signed. A profile always includes the root.

**Reuse the same middle axis** as above for a direct sum per key. If the two middle axes describe different groupings of the same ordered records, `@` uses both labels per record. With `Groups`, each input row needs a key. Use `Words` or `Hierarchy` for spaces too large to list.

## Multiply two dense rules on 2¹²⁸ rows

~~~python
from wittmatrix import Matrix, Words

p = Words(64, depth=9)
q = Words(64, depth=9, side="suffix")
a = Matrix(p, q, [1]*10)
b = Matrix(p, q, [3**k for k in range(10)])
w = [[1 + (i+j) % 4 for j in range(4)] for i in range(64)]

c = a.compose(b.T, factors=w)    # A @ diag(w_word) @ B.T
print(c[32, 58])
print(c["C"*29 + "B"*35, "ABCD"*16])
y = c.apply_factors(w)           # apply the product to a factored vector
print(y[35], y.total())
~~~

Each word position selects a local factor by its letter A, B, C or D. Their product gives one diagonal weight. For correlated weights, `q.markov(initial, transitions)` sums by key using a four-state process. For example, `m = q.markov([1]*4, 1 - np.eye(4, dtype=int))` with NumPy imported as `np` excludes every word with equal neighboring letters. Use `a.compose(b.T, masses=m)` to reuse those sums.

Indices are zero-based, with words in lexicographic order. The two key maps act on a truncated slope starting at zero. The prefix map applies the written letters, the suffix map applies their inverses in reverse order. Both retain the first nine trits in this example. The unweighted product `a @ b.T` is aligned. The middle of `a @ b` uses two different maps and can be much more expensive.

## Raise an oriented matrix to a trillion

~~~python
from wittmatrix import Matrix

k = Matrix.cancellation(250, depth=9, modulus=3)
power = k**(10**12)
print(power.plan())               # ('WalkCore(83)',)
u = "C"*240 + "AAAACACACC"
v = "AAAACAACCC" + "C"*240
print(power[u, v])                # 2
~~~

Here each side has 2⁵⁰⁰ words. The small matrix has 83 indices and the eventual rank is 73. [The rank experiment](RESULTS.md#when-a-power-shrinks) explains the difference and why a one-letter change matters.

## One key per leaf

When every ternary key occurs exactly once in order, products remain in the same family. Use `Hierarchy` for exact integer, rational or modular arithmetic. The following identity checks every entry implicitly.

~~~python
from wittmatrix import Hierarchy

a = Hierarchy([1]*101)
b = Hierarchy([(-2)**k for k in range(101)])
c = a @ b
assert c.shape == (3**100, 3**100)
assert len(c.coefficients) == 101
assert c @ a.inverse() == b
~~~

## Operations and limits

| Operation | Contract |
|---|---|
| `Matrix(rows, cols, coefficients=None, *, modulus=None)` | Both axes have the same depth, 1 to 12. Integer inputs stay exact. Floating inputs use double precision. Modular computations require integers and a common modulus at least 2. |
| `a @ b`, `a.T`, `a[i,j]`, `a.plan()` | Lazy products, transpose, one entry and list of factors. A long chain may need a whole key vector for one entry. |
| `a.compose(b, weights=w)` | One explicit weight per middle record. Alternatives are `factors=` for integer word weights or `masses=` for sums per key. Both alternatives require identical middle maps. |
| `a @ v`, `a.matvec(v, compact=True)` | Explicit input. The default expands the output. Compact mode returns a `Result` with one value per row key. |
| `a.apply_bins(sums)`, `a.apply_factors(w)` | Compact output from column **sums** or from integer letter factors. A `Result(axis, values)` instead holds a **value per record** at each key. `a @ result` accounts for its multiplicities. |
| `result[i]`, `result.total()`, `result.expand()` | Read one value, sum over all actual records, or list every record when feasible. Explicit word key arrays stop at length 11. `a.to_dense()` defaults to at most one million cells. |
| `a ** e` | Positive integer powers of a square matrix. Special cases include diagonal blocks, sparse paths, short residual words and small key spaces. General expansions above 512 factors raise. Nonmodular powers above 10,000 and large estimated diagonal powers are guarded. |
| `h.solve(v, shift=s)`, `h.inverse(shift=s) @ a` | Solve with **sI + h** in float64. Requires the same axis on both sides of h, a single nonnegative profile and positive shift. Inverse compositions require a matching axis. Check residuals for ill-conditioned data. |
| `Hierarchy(coefficients, modulus=...)` | No depth cap. Supports `@`, indexing, `.trace()`, `.inverse()` and integer powers including zero and negative exponents where invertible. Explicit vector action still needs every vector entry. |

For an unweighted product with opposite word maps, the library enumerates at most ten residual letters. Counts modulo a power of three can shorten the middle. At depths up to five a two-key recurrence also handles long unreduced words. At larger depths a request outside the supported cases raises before enumerating a long word space. Integer bit lengths, the number of keys and explicit inputs remain real costs. See [results and limits](RESULTS.md).
