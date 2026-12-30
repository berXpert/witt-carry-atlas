# Scout: sparse single-trit context compression fails at one product

**Evidence status:** finite exhaustive exclusion on the 78 published short-pair witnesses; independently regenerated endpoints; no Lean proof. Source main `7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd`; published knowledge index `ef6069cbcb3f2abca259dc4a923935e41b6308fe`.

The indexed phrase “trusted context” recovered [Chapter 18 recovery, lines 212–228](https://github.com/berXpert/witt-carry-atlas/blob/7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd/research/chapter18/duality/recovery/README.md#L212-L228). It distinguishes side information, raw access, and shared linear compression. This suggests extending the [Chapter 17 one-product circuit](https://github.com/berXpert/witt-carry-atlas/blob/7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd/research/chapter17/scaling/README.md#L81-L105).

For the twelve-digit window, retain the four mandatory changing readings at 972, 984, 988, 990. Two unchanged context readings at 729 and 954 enable a single product. Can a single linear feature of at most two context readings replace them, preserving three-erasure protection?

The scout reconstructed all 80 witness endpoints through degree 990 with independent modular integral ghost recursion and verified all 78 signed differences. There are 15 nonzero context axes. The one- and two-coordinate sketches (single coordinates and sums/differences of pairs) give 225 raw candidates, 197 distinct modulo translation and nonzero scaling. For each, the search exhausts 7,381 unordered normalized factor pairs on the four mandatory inputs and the sketch, then all eligible output triples using singleton, distance-two, and distance-three miss sets. Zero schedules passed.

Positive control: the known dual-context factor `g=(d+f)(b-d+e+f)` and three output forms give extended distances 4, 5, 6 on 33, 25, 20 pairs respectively.

This excludes a single context sketch supported on at most two raw context axes at one multiplication, with the four specified changing inputs. It does not exclude dense linear sketches, nonlinear encodings, more gates, other information supplied independently to a decoder, or prove census completeness beyond the published witnesses. Computing a linear feature still requires reading all its raw coordinates; those are not free.

## Reproducible recipe

Regenerate the ledgers using [scaling replay](https://github.com/berXpert/witt-carry-atlas/blob/7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd/research/chapter17/scaling/README.md#L175-L186). In a temporary copy of [five.py](https://github.com/berXpert/witt-carry-atlas/blob/7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd/research/chapter17/scaling/five.py), retain the exact `one(x,y,w)` function and data readers, replacing the experiment loop with:

```python
A, x, y, w = read(12)
J, B = context(12)
s = [0, 2, 5, 7]
seen = set()
for i in range(len(J)):
    for j in range(i, len(J)):
        for b in ([0] if i == j else [1, 2]):
            z = (B[:, i] + b * B[:, j]) % 3
            z = (z - z[0]) % 3
            first = next((v for v in z if v), 1)
            z = z * first % 3
            key = tuple(z)
            if key in seen:
                continue
            seen.add(key)
            assert one(np.c_[x[:, s], z], np.c_[y[:, s], z], w) is None
assert len(seen) == 197
```

## Next target

The pair-context matrix has rank 13. Ask whether *any* single linear sketch of the common context can substitute for the two context inputs at one product. Seek slope-based constraints or exact quotient enumeration; compare a two-coordinate known negative and the published two-feature positive. Keep the four mandatory active coordinates fixed and report raw-access cost separately from feature dimension.
