"""Plan entire repeated sequences. Operators are in written matrix order."""
from dataclasses import dataclass
from operator import index
import torch

from .nested import reduce_family
from .planner import Candidate, operator_candidate, profile


def _family(operators):
    unique,ids,positions = [],{},[]
    for operator in operators:
        if id(operator) not in ids:
            ids[id(operator)] = len(unique)
            unique.append(operator)
        positions.append(ids[id(operator)])
    if not unique:
        raise ValueError("empty sequence")
    return unique,positions


def _times(repeat):
    if index(repeat)<1:
        raise ValueError("expected at least one repetition")
    return index(repeat)


def compile_chain(operators,*,repeat=1,**options):
    """Compile (A B ... Z)^repeat. Repeated objects are reduced only once.

    Input error checks in reduce_family apply before composition. Check
    composed error separately, especially on ill-conditioned sequences.
    """
    repeat = _times(repeat)
    unique,positions = _family(operators)
    ops = reduce_family(unique,**options).operators
    out = ops[positions[0]]
    for i in positions[1:]:
        out = out @ ops[i]
    return out.power(repeat) if repeat>1 else out


@dataclass(frozen=True)
class _Periodic:
    spectrum: torch.Tensor
    width: int

    @property
    def nbytes(self):
        return self.spectrum.numel()*self.spectrum.element_size()

    def __call__(self,x):
        return torch.fft.irfft(torch.fft.rfft(x)*self.spectrum,n=self.width)


@torch.no_grad()
def profile_chain(operators,probes,*,repeat=1,ranks=(1,4),periodic=False,
                  batch=1,repeats=7,max_bytes=None,extra=(),max_error=1e-5):
    """Compare the original chain, shared-basis variants and other candidates.

    Every operator needs a tensor state size (module or nbytes). periodic
    opts into a circulant hypothesis for the whole composition, tested on
    probes. Validate on independent data. Only use ranks=() for operators
    that lack wittalgebra-compatible snapshots.
    """
    repeat = _times(repeat)
    unique,positions = _family(operators)
    stages = tuple(unique[i] for i in positions)
    def chain(x):
        for _ in range(repeat):
            for op in reversed(stages):
                x = op(x)
        return x
    size = sum(operator_candidate("stage",op).min_bytes for op in unique)
    candidates = [operator_candidate("sequential",chain,nbytes=size)]
    for rank in ranks:
        def build(k=index(rank)):
            return compile_chain(stages,repeat=repeat,max_rank=k,max_error=max_error)
        candidates.append(Candidate(f"shared-{rank}",build))
    if periodic:
        n = probes.size(-1)
        def spectrum():
            # For a circulant map, the impulse response is its first column.
            v = probes.new_zeros(1,n)
            v[0,0] = 1.
            y = chain(v)
            if y.shape!=v.shape:
                raise ValueError("circulant hypothesis requires square operator")
            return _Periodic(torch.fft.rfft(y[0]),n)
        candidates.append(Candidate("cyclic-fft",spectrum,2*(1+n//2)*probes.element_size()))
    return profile(chain,[*candidates,*extra],probes,batch=batch,repeats=repeats,
                   max_bytes=max_bytes)
