"""Measured CPU representation selection for batched real linear maps.

Each candidate builds a callable taking torch row batches [batch, inputs]
and returning [batch, outputs]. The profile is reusable across different
latency, accuracy and deployed-state budgets for that same workload.
"""
from dataclasses import dataclass, field
from math import isfinite
from operator import index
from statistics import median
from time import perf_counter
from typing import Callable, Optional

import torch


def _count(value, name, *, lower=0):
    if isinstance(value, bool) or index(value)<lower:
        raise ValueError(f"expected integer {name} >= {lower}")
    return index(value)


def _budget(size):
    return None if size is None else _count(size,"max_bytes")


@dataclass(frozen=True)
class Candidate:
    """A deferred build. min_bytes permits skipping work before allocation.

    build() returns (callable, deployed_bytes), a callable with .nbytes,
    or a PyTorch module. setup_s charges known costs incurred elsewhere.
    """
    name: str
    build: Callable
    min_bytes: int = 0
    setup_s: float = 0.

    def __post_init__(self):
        if (not isinstance(self.name,str) or not self.name or not callable(self.build)
                or not isfinite(self.setup_s) or self.setup_s<0):
            raise ValueError("expected a named builder with finite nonnegative setup time")
        _count(self.min_bytes,"min_bytes")


@dataclass(frozen=True)
class Record:
    name: str
    nbytes: Optional[int]
    setup_s: float
    call_s: Optional[float]
    error: Optional[float]
    reason: Optional[str] = None


@dataclass(frozen=True)
class Plan:
    """One representation. Times include no charge for profiling other candidates."""
    name: str
    nbytes: int
    setup_s: float
    call_s: float
    error: float
    calls: int
    batch: int
    search_s: float
    setup_paid: bool
    _apply: Callable = field(repr=False)
    _width: int = field(repr=False)
    _dtype: torch.dtype = field(repr=False)

    @property
    def total_s(self):
        return (0. if self.setup_paid else self.setup_s)+self.calls*self.call_s

    @torch.no_grad()
    def __call__(self,x):
        if (x.device.type!="cpu" or x.dtype!=self._dtype or not x.ndim
                or x.shape[-1]!=self._width):
            raise ValueError("wrong input width, dtype or device")
        y = self._apply(x.reshape(-1,self._width))
        return y.reshape(*x.shape[:-1],y.size(-1))


@dataclass(frozen=True)
class Catalog:
    """A live profile retains all successful candidates until it is released."""
    records: tuple
    batch: int
    search_s: float
    _operators: dict = field(repr=False)
    _width: int = field(repr=False)
    _dtype: torch.dtype = field(repr=False)

    def frontier(self,*,rtol=1e-5,max_bytes=None):
        """First integer call count where each new best cold-start plan takes over.

        This uses a finite scan of pairwise breakpoints of measured cost lines.
        It never reruns the candidate operators. Ties follow choose().
        """
        self.choose(calls=1,rtol=rtol,max_bytes=max_bytes)
        rows = [r for r in self.records if r.reason is None and r.error<=rtol
                and (max_bytes is None or r.nbytes<=max_bytes)]
        boundaries = {1}
        for i,left in enumerate(rows):
            for right in rows[:i]:
                slope = left.call_s-right.call_s
                if not slope:
                    continue
                crossing = (right.setup_s-left.setup_s)/slope
                if isfinite(crossing) and crossing>=1:
                    boundaries.update((int(crossing),int(crossing)+1))
        changes = []
        for count in sorted(boundaries):
            winner = self.choose(calls=count,rtol=rtol,max_bytes=max_bytes).name
            if not changes or winner!=changes[-1][1]:
                changes.append((count,winner))
        return tuple(changes)

    def choose(self,*,calls=1,rtol=1e-5,max_bytes=None,setup_paid=False):
        """Minimize setup + calls*latency, or steady-state latency if setup_paid.

        rtol applies to the worst sampled per-vector relative output error.
        max_bytes caps deployed operator tensor storage, not total process RAM.
        """
        calls = _count(calls,"calls",lower=1)
        max_bytes = _budget(max_bytes)
        if not isfinite(rtol) or rtol<0:
            raise ValueError("expected a finite, nonnegative tolerance")
        valid = [r for r in self.records if r.reason is None and r.error<=rtol
                 and (max_bytes is None or r.nbytes<=max_bytes)]
        if not valid:
            details = [f"{r.name} ({r.reason or f'{r.nbytes} bytes, error {r.error:.3g}'})"
                       for r in self.records]
            raise ValueError("no feasible representation. "+" | ".join(details))
        chosen = min(valid,key=lambda r:((0 if setup_paid else r.setup_s)+calls*r.call_s,
                                         r.nbytes,r.error,r.name))
        return Plan(chosen.name,chosen.nbytes,chosen.setup_s,chosen.call_s,chosen.error,
                    calls,self.batch,self.search_s,setup_paid,self._operators[chosen.name],
                    self._width,self._dtype)


def _state(result):
    if isinstance(result,tuple):
        op,size = result
    elif hasattr(result,"nbytes"):
        op,size = result,result.nbytes
    elif isinstance(result,torch.nn.Module):
        op = result
        size = sum(t.numel()*t.element_size() for t in result.state_dict().values())
    else:
        raise TypeError("provide an operator with its deployed state size")
    if not callable(op):
        raise TypeError("expected a callable")
    return op,_count(size,"nbytes")


def _check_output(y,x):
    if (not isinstance(y,torch.Tensor) or y.ndim!=2 or y.shape[0]!=len(x)
            or not y.shape[1] or y.device.type!="cpu" or y.dtype!=x.dtype
            or not torch.isfinite(y).all()):
        raise ValueError("invalid output shape, dtype, device or finite values")


def _max_error(op,inputs,expected):
    error = 0.
    for x,target in zip(inputs,expected):
        # A private input avoids corrupting the reference or another candidate.
        source = x.clone()
        result = op(source)
        _check_output(result,x)
        if not torch.equal(x,source) or target.shape!=result.shape:
            raise ValueError("mutated input or incorrect output width")
        residual = (result.double()-target.double()).norm(dim=1)
        scale = target.double().norm(dim=1)
        relative = residual/scale.clamp_min(1e-300)
        if not torch.isfinite(relative).all():
            raise ValueError("non-finite relative error")
        error = max(error,float(relative.max()))
    return error


@torch.no_grad()
def profile(reference,candidates,probes,*,batch=1,repeats=7,max_bytes=None):
    """Measure and validate the candidates on CPU. Each row of probes is one input.

    The reference and candidates must be deterministic and side-effect-free.
    Times include callable invocation and any conversions it performs. Rotate
    timing order after validation and a warmup. Failed builds stay in records.
    """
    started = perf_counter()
    batch = _count(batch,"batch",lower=1)
    repeats = _count(repeats,"repeats",lower=1)
    limit = _budget(max_bytes)
    choices = tuple(candidates)
    if not choices or len({c.name for c in choices})!=len(choices):
        raise ValueError("expected uniquely named candidates")
    if (probes.ndim!=2 or len(probes)<batch or not probes.size(1) or probes.device.type!="cpu"
            or probes.dtype not in (torch.float32,torch.float64) or not torch.isfinite(probes).all()):
        raise ValueError("provide at least one full batch of finite real CPU probe rows")
    xs = probes.detach().contiguous().split(batch)
    expected = []
    for x in xs:
        y = reference(x.clone())
        _check_output(y,x)
        if expected and expected[0].size(1)!=y.size(1):
            raise ValueError("reference changed output width")
        expected.append(y.clone())

    records,ops,inner = {},{},{}
    for c in choices:
        if limit is not None and c.min_bytes>limit:
            records[c.name] = Record(c.name,None,0.,None,None,"skipped before build, over byte limit")
            continue
        setup = size = error = None
        begin = perf_counter()
        try:
            op,size = _state(c.build())
            setup = perf_counter()-begin+c.setup_s
            if limit is not None and size>limit:
                records[c.name] = Record(c.name,size,setup,None,None,"over byte limit")
                del op
                continue
            error = _max_error(op,xs,expected)
            start = perf_counter()
            op(xs[0])
            elapsed = perf_counter()-start
            inner[c.name] = max(1,min(64,int(.0002/max(1e-9,elapsed))))
            records[c.name] = Record(c.name,size,setup,None,error)
            ops[c.name] = op
        except Exception as exc:
            if setup is None:
                setup = perf_counter()-begin+c.setup_s
            records[c.name] = Record(c.name,size,setup,None,error,f"{type(exc).__name__} {exc}")

    names = list(ops)
    samples = {name:[] for name in names}
    for step in range(repeats):
        offset = step%max(1,len(names))
        x = xs[step%(len(probes)//batch)]
        for name in names[offset:]+names[:offset]:
            if name not in ops:
                continue
            op,k = ops[name],inner[name]
            try:
                t = perf_counter()
                for _ in range(k):
                    op(x)
                samples[name].append((perf_counter()-t)/k)
            except Exception as exc:
                del ops[name]
                r = records[name]
                records[name] = Record(name,r.nbytes,r.setup_s,None,r.error,f"timing failed {exc}")
    for name in ops:
        r = records[name]
        records[name] = Record(name,r.nbytes,r.setup_s,median(samples[name]),r.error)
    return Catalog(tuple(records.values()),batch,perf_counter()-started,ops,
                   probes.size(1),probes.dtype)


def select(reference,candidates,probes,*,batch=1,repeats=7,max_bytes=None,
           calls=1,rtol=1e-5,setup_paid=False):
    """Retain just the winning representation."""
    catalog = profile(reference,candidates,probes,batch=batch,repeats=repeats,max_bytes=max_bytes)
    return catalog.choose(calls=calls,rtol=rtol,max_bytes=max_bytes,setup_paid=setup_paid)


def operator_candidate(name,op,*,nbytes=None,setup_s=0.):
    """Enter a fitted tree, module or custom measured callable into a profile."""
    op,size = _state(op if nbytes is None else (op,nbytes))
    return Candidate(name,lambda:(op,size),min_bytes=size,setup_s=setup_s)


def _matrix(a,dim):
    if a.device.type!="cpu" or a.ndim!=dim or not a.numel() or a.dtype not in (torch.float32,torch.float64):
        raise ValueError("expected a nonempty float32 or float64 CPU tensor")


def toeplitz_candidate(column,row=None,*,name="fft"):
    """Exact symmetric or nonsymmetric square Toeplitz map from boundary data."""
    _matrix(column,1)
    row = column if row is None else row
    _matrix(row,1)
    if column.shape!=row.shape or column.dtype!=row.dtype or column[0]!=row[0]:
        raise ValueError("incompatible Toeplitz column and row")
    n = len(row)
    def build():
        kernel = torch.cat((column,column.new_zeros(1),row[1:].flip(0)))
        spectrum = torch.fft.rfft(kernel)
        def apply(x):
            return torch.fft.irfft(torch.fft.rfft(x,n=2*n)*spectrum,n=2*n)[...,:n]
        return apply,spectrum.numel()*spectrum.element_size()
    return Candidate(name,build,min_bytes=2*(n+1)*column.element_size())


def _randomized(a,r,seed):
    # A single randomized range finder, followed by a small SVD of Q.T @ A.
    m,n = a.shape
    width = min(m,n,r+8)
    rng = torch.Generator().manual_seed(seed)
    q = torch.linalg.qr(a@torch.randn(n,width,dtype=a.dtype,generator=rng)).Q
    u,s,vt = torch.linalg.svd(q.T@a,full_matrices=False)
    left = ((q@u[:,:r])*s[:r]).contiguous()
    right = vt[:r].clone(memory_format=torch.contiguous_format)
    return (lambda x:(x@right.T)@left.T),r*(m+n)*a.element_size()


def dense_candidates(matrix,*,ranks=(),fft=True,numpy=True,seed=35):
    """Profile existing dense storage with PyTorch, NumPy, FFT and chosen SVD ranks.

    The FFT candidate verifies the full Toeplitz condition before using boundary
    data. A non-Toeplitz matrix produces a rejected candidate in the profile.
    """
    _matrix(matrix,2)
    m,n = matrix.shape
    size = matrix.numel()*matrix.element_size()
    choices = [operator_candidate("torch",lambda x:x@matrix.T,nbytes=size)]
    if numpy:
        def as_numpy():
            weights = matrix.detach().numpy()
            return (lambda x:torch.from_numpy(x.detach().numpy()@weights.T)),size
        choices.append(Candidate("numpy",as_numpy,min_bytes=size))
    if fft and n==m:
        def verified():
            if not torch.equal(matrix[:-1,:-1],matrix[1:,1:]):
                raise ValueError("not Toeplitz")
            return toeplitz_candidate(matrix[:,0],matrix[0]).build()
        choices.append(Candidate("fft",verified,min_bytes=2*(n+1)*matrix.element_size()))
    for rank in ranks:
        r = _count(rank,"rank",lower=1)
        if r>min(m,n):
            raise ValueError("requested rank exceeds matrix dimensions")
        choices.append(Candidate(f"svd-{r}",lambda r=r:_randomized(matrix,r,seed),
                                 min_bytes=r*(m+n)*matrix.element_size()))
    return choices


def _expand(apply,width,dtype,cap):
    """Build a row-oriented dense product in panels, subject to a hard size cap."""
    elem = torch.empty((),dtype=dtype).element_size()
    size = width*width*elem
    if size>cap:
        raise ValueError("dense expansion exceeds max_dense_bytes")
    dense = torch.empty(width,width,dtype=dtype)
    for start in range(0,width,32):
        rows = min(32,width-start)
        inputs = dense.new_zeros(rows,width)
        inputs[:,start:start+rows].fill_diagonal_(1)
        y = apply(inputs)
        _check_output(y,inputs)
        if y.shape!=inputs.shape:
            raise ValueError("expected square operator")
        dense[start:start+rows].copy_(y)
    return (lambda x:x@dense),size


def operator_candidates(op,width,dtype,*,nbytes=None,max_dense_bytes=64<<20):
    """A square implicit map and its optional small, tiled dense export."""
    width = _count(width,"width",lower=1)
    cap = _count(max_dense_bytes,"max_dense_bytes")
    if dtype not in (torch.float32,torch.float64):
        raise ValueError("choose float32 or float64")
    direct = operator_candidate("original",op,nbytes=nbytes)
    size = width*width*torch.empty((),dtype=dtype).element_size()
    return [direct,Candidate("expanded",lambda:_expand(op,width,dtype,cap),min_bytes=size)]


def product_candidates(left,right,*,ranks=(),max_compiled_bytes=256<<20):
    """Snapshot product AB. Bound compilation of the untruncated intermediate.

    Requires two wittalgebra.Tree snapshots. Costs for fitting the inputs
    are shared and excluded. The expanded sibling tree can grow with depth.
    The cap applies to each predicted output payload before compilation.
    """
    from wittalgebra import Tree,compose,block_product,multiply,compress
    from witttree import levels
    if (not isinstance(left,Tree) or not isinstance(right,Tree)
            or left.width!=right.width or left.leaves.dtype!=right.leaves.dtype):
        raise ValueError("provide compatible wittalgebra.Tree snapshots")
    cap = _count(max_compiled_bytes,"max_compiled_bytes")
    n = left.width
    source_size = left.nbytes+(0 if left is right else right.nbytes)
    def lazy():
        op = compose(left,right)
        return op,source_size+(0 if op.middle is None else n*op.middle.element_size())
    out = [operator_candidate("chain",lambda x:left(right(x)),nbytes=source_size),
           Candidate("lazy",lazy,min_bytes=source_size)]
    if left.leaves.shape!=right.leaves.shape:
        return out
    elem = left.leaves.element_size()
    base = left.leaves.numel()*elem+n*left.order.element_size()
    carry = 0
    local_size = tree_size = base
    for h in levels(len(left.leaves)):
        a,b = left.ranks.get(h,0),right.ranks.get(h,0)
        local_size += (2*n*(a+b)+h*a*b)*elem
        tree_size += 2*n*(a+b+carry)*elem
        carry += min(a,b)

    def compile_candidate(size,build):
        if size>cap:
            raise ValueError("compilation exceeds max_compiled_bytes")
        return build(left,right)
    out.extend([Candidate("block",lambda:compile_candidate(local_size,block_product),local_size),
                Candidate("tree",lambda:compile_candidate(tree_size,multiply),tree_size)])
    for rank in ranks:
        r = _count(rank,"rank")
        def reduced(r=r):
            return compress(compile_candidate(tree_size,multiply),max_rank=r)[0]
        out.append(Candidate(f"tree-{r}",reduced,min_bytes=base))
    return out


def sequence_candidates(models,*,power=1,max_rank=4,max_error=1e-5):
    """Try direct applications versus a jointly reduced product (ABC...)**power.

    Inputs must already have a representation supported by reduce_family.
    Identity-sharing is respected in both reduction and input size estimates.
    An incompatible family is rejected, leaving the direct path available.
    """
    from .sequence import compile_chain
    models = tuple(models)
    if not models:
        raise ValueError("empty sequence")
    power = _count(power,"power",lower=1)
    sources = {id(m):m for m in models}
    size = sum(_state(m)[1] for m in sources.values())

    def direct(x):
        for _ in range(power):
            for op in reversed(models):
                x = op(x)
        return x

    def reduced():
        return compile_chain(models,repeat=power,max_rank=max_rank,max_error=max_error)

    return [operator_candidate("sequence",direct,nbytes=size),Candidate("shared",reduced)]
