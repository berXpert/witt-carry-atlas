"""Unitary transforms for A[p(i), p**s(j)] = A[i,j], s in {+1,-1}."""
from dataclasses import dataclass
from functools import cached_property
from math import gcd, sqrt
from operator import index

import numpy as np


@dataclass(frozen=True, eq=False)
class Group:
    slots: np.ndarray
    negative: np.ndarray
    offset: int


class Layout:
    """The Fourier coordinates of a permutation, grouped by exact frequency."""
    def __init__(self, p):
        p = np.asarray(p)
        n = len(p)
        if (p.shape != (n,) or p.dtype.kind not in "iu" or n < 1 or
                not np.array_equal(np.sort(p), np.arange(n))):
            raise ValueError("invalid permutation")
        self.permutation = p.astype(np.intp)
        self.permutation.flags.writeable = False
        self.n = n
        used = np.zeros(n, bool)
        cycles = []
        for start in range(n):
            if not used[start]:
                cycle = []
                j = start
                while not used[j]:
                    used[j] = True
                    cycle.append(j)
                    j = int(p[j])
                cycles.append(np.asarray(cycle, dtype=np.intp))
        self.cycles = tuple(cycles)
        self.lengths = tuple(map(len, cycles))
        self.order = np.concatenate(cycles)
        self.inverse = np.argsort(self.order)
        self.offsets = np.cumsum((0,) + self.lengths)
        self.spans = tuple(slice(i,j) for i,j in zip(self.offsets, self.offsets[1:]))
        self.which = np.repeat(np.arange(len(cycles)), self.lengths)

        by_freq = {}
        for span, length in zip(self.spans,self.lengths):
            for k in range(length):
                d = gcd(k, length)
                by_freq.setdefault((k//d,length//d), []).append(span.start+k)
        buckets = {}
        for f, slots in by_freq.items():
            buckets.setdefault(len(slots), []).append(f)

        # Each row holds one slot per cycle with that frequency.
        self.row = np.empty(n, dtype=np.intp)
        self.col = np.empty(n, dtype=np.intp)
        count = 0
        groups = []
        for width, freqs in sorted(buckets.items()):
            ids = {f:i for i,f in enumerate(freqs)}
            negative = np.array([ids[-k % d,d] for k,d in freqs])
            slots = np.array([by_freq[f] for f in freqs])
            self.row[slots] = count + width*np.arange(slots.size).reshape(slots.shape)
            self.col[slots] = np.arange(width)
            groups.append(Group(slots, negative, count))
            count += slots.size * width
        self.groups = tuple(groups)
        self.size = count

    def pair(self, i, j):
        """Locations of the common frequencies of two cycles."""
        p, q = self.lengths[i], self.lengths[j]
        g = gcd(p, q)
        x = self.row[self.spans[i]][::p//g]
        y = self.col[self.spans[j]][::q//g]
        return x+y, sqrt(p*q)/g

    def encode(self, samples, sign, label, status):
        data = np.empty(self.size, dtype=complex)
        for i, rows in enumerate(self.cycles):
            for j, cols in enumerate(self.cycles):
                ix, scale = self.pair(i,j)
                wave = np.asarray(samples(rows[:len(ix)],int(cols[0])),dtype=np.float64)
                data[ix] = scale * np.fft.fft(wave)
        return Cyclic(self, data, sign, label, status)


def _vector(x, n):
    a = np.asarray(x)
    if (a.ndim not in (1,2) or len(a) != n or a.dtype.kind not in "biufc"
            or not np.isfinite(a).all()):
        raise ValueError("expected a finite numeric vector or n by k array")
    return a.astype(complex if a.dtype.kind == "c" else float, copy=False)


class Cyclic:
    """A spectral map. At output frequency f, read input frequency sign*f."""
    kind = "cycle-fft"

    def __init__(self, layout, data, sign, label, status):
        if sign not in (1,-1) or not np.isfinite(data).all():
            raise ValueError("invalid sign or nonfinite spectral coefficients")
        self.layout, self.data, self.sign = layout, data, sign
        self.data.flags.writeable = False
        self.label, self.status = label, status
        self.shape = (layout.n, layout.n)
        self.slots = layout.size
        self.blocks = tuple(data[g.offset:g.offset+g.slots.size*g.slots.shape[1]]
                            .reshape(len(g.slots), g.slots.shape[1], g.slots.shape[1])
                            for g in layout.groups)

    def __repr__(self):
        return (f"Cyclic(n={self.shape[0]}, slots={self.slots}, sign={self.sign}, "
                f"max_width={len(self.layout.cycles)}, status={self.status!r})")

    @property
    def widths(self):
        return {g.slots.shape[1]:len(g.slots) for g in self.layout.groups}

    def to_basis(self, vector):
        x = _vector(vector, self.layout.n)[self.layout.order]
        out = np.empty(x.shape, dtype=complex)
        for s in self.layout.spans:
            out[s] = np.fft.fft(x[s], axis=0, norm="ortho")
        return out

    def from_basis(self, coeff):
        coeff = _vector(coeff, self.layout.n)
        out = np.empty(coeff.shape, dtype=complex)
        for s in self.layout.spans:
            out[s] = np.fft.ifft(coeff[s], axis=0, norm="ortho")
        return out[self.layout.inverse]

    def apply_basis(self, coeff):
        x = _vector(coeff, self.layout.n)
        y = np.empty(x.shape, dtype=complex)
        for g, h in zip(self.layout.groups, self.blocks):
            v = x[g.slots]
            if self.sign < 0:
                v = v[g.negative]
            if v.ndim == 2:
                y[g.slots] = np.einsum("bij,bj->bi", h, v)
            else:
                y[g.slots] = h @ v
        return y

    def __matmul__(self, other):
        if not isinstance(other, Cyclic):
            x = self.from_basis(self.apply_basis(self.to_basis(other)))
            return x if np.iscomplexobj(other) else x.real.copy()
        if self.layout is not other.layout and not np.array_equal(
                self.layout.permutation, other.layout.permutation):
            raise ValueError("incompatible permutations")
        data = np.empty_like(self.data)
        for g, a, b in zip(self.layout.groups, self.blocks, other.blocks):
            # B acts first. The left operator tells us which B block to use.
            z = b if self.sign > 0 else b[g.negative]
            out = data[g.offset:g.offset+a.size].reshape(a.shape)
            if a.shape[1] == 1:
                np.multiply(a, z, out=out)
            else:
                np.matmul(a, z, out=out)
        status = "sampled" if "sampled" in (self.status, other.status) else "derived"
        return Cyclic(self.layout, data, self.sign*other.sign, self.label, status)

    @property
    def T(self):
        data = np.empty_like(self.data)
        for g, a in zip(self.layout.groups,self.blocks):
            z = a if self.sign > 0 else a[g.negative]
            data[g.offset:g.offset+a.size] = z.conj().swapaxes(1,2).ravel()
        return Cyclic(self.layout, data, self.sign, self.label, self.status)

    def singular_values(self):
        """All singular values in descending order. Frequency reversal is unitary."""
        chunks = [np.linalg.svd(a, compute_uv=False).ravel() if a.shape[1] > 1
                  else np.abs(a).ravel() for a in self.blocks]
        return np.sort(np.concatenate(chunks))[::-1]

    def __pow__(self, e):
        e = index(e)
        if e < 0:
            raise ValueError("only nonnegative integer powers are supported")
        if not e:
            data = np.empty_like(self.data)
            for g, a in zip(self.layout.groups,self.blocks):
                data[g.offset:g.offset+a.size].reshape(a.shape)[:] = np.eye(a.shape[1])
            return Cyclic(self.layout, data, 1, self.label, "identity")
        base, result = self, None
        while e:
            if e & 1:
                result = base if result is None else result @ base
            e >>= 1
            if e:
                base = base @ base
        return result

    @cached_property
    def _waves(self):
        def wave(i, j):
            ix, scale = self.layout.pair(i,j)
            return np.fft.ifft(self.data[ix]/scale).real.copy()
        r = range(len(self.layout.cycles))
        return tuple(tuple(wave(i,j) for j in r) for i in r)

    def __getitem__(self, ij):
        i,j = map(index,ij)
        l = self.layout
        if not 0 <= i < l.n or not 0 <= j < l.n:
            raise IndexError("matrix index out of bounds")
        x,y = l.inverse[i], l.inverse[j]
        a,b = l.which[x], l.which[y]
        h = self._waves[a][b]
        return h[(x-l.offsets[a]-self.sign*(y-l.offsets[b])) % len(h)]

    def to_dense(self, *, limit=10_000_000):
        """Reconstruct only on request. Memory and time include every entry."""
        l = self.layout
        if l.n*l.n > limit:
            raise ValueError("dense output exceeds cell limit")
        a = np.empty(self.shape, dtype=float)
        for i, rows in enumerate(l.cycles):
            for j, cols in enumerate(l.cycles):
                h = self._waves[i][j]
                q = len(cols)
                # Windows of h give h[x+y]. Reverse a shifted window for h[x-y].
                shift = (1-q) % len(h) if self.sign == 1 else 0
                stream = np.resize(np.roll(h, -shift), len(rows)+q-1)
                tile = np.lib.stride_tricks.sliding_window_view(stream, q)
                a[np.ix_(rows,cols)] = tile[:,::-1] if self.sign == 1 else tile
        return a
