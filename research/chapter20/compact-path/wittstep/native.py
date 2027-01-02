"""Opt-in native, inference-only CPU execution of factorized linear maps.

C++17 compiler needed only when invoking a native forward or backend().
Code is compiled into a private temporary directory and loaded once per process.
"""
import ctypes as ct
from copy import deepcopy
from functools import lru_cache
from operator import index
from pathlib import Path
import platform
import subprocess
import tempfile

import torch
from torch import nn
from torch.nn import functional as F
from wittalgebra.observe import IOProjection


@lru_cache(maxsize=2)
def _lib(scalar):
    system = platform.system()
    if system not in ("Darwin","Linux"):
        raise RuntimeError("native factors support macOS and Linux with a C++17 compiler")
    source = Path(__file__).with_suffix(".cpp")
    machine = platform.machine().lower()
    tune = (["-DWITT_SCALAR"] if scalar else
            ["-mcpu=native"] if machine in ("arm64","aarch64") else [])
    with tempfile.TemporaryDirectory(prefix="wittstep-") as tmp:
        path = Path(tmp)/"kernel.so"
        command = ["c++","-O3","-std=c++17","-ffp-contract=off","-fPIC",
                   "-dynamiclib" if system=="Darwin" else "-shared",*tune,
                   str(source),"-o",str(path)]
        subprocess.run(command,check=True)
        lib = ct.CDLL(str(path))
        lib.wittstep_backend.argtypes = []
        lib.wittstep_backend.restype = ct.c_char_p
        lib.wittstep_factors.argtypes = [ct.c_void_p]+[ct.c_int]*4+[ct.c_void_p]*6+[ct.c_int]*2
        lib.wittstep_factors.restype = ct.c_int
    return lib


def backend(*,scalar=False):
    """Compile and report 'arm64-dotprod' or 'scalar'."""
    return _lib(bool(scalar)).wittstep_backend().decode("ascii")


def _pack(w,bits):
    n,k = w.shape
    limit = (1<<(bits-1))-1
    step = (w.abs().amax(1)/limit).clamp_min(torch.finfo(w.dtype).tiny)
    q = (w/step[:,None]).round().clamp(-limit,limit).to(torch.int8)
    q = F.pad(q,(0,(-k)%16,0,(-n)%8))
    q = q.reshape(len(q)//8,8,-1,4).transpose(1,2).contiguous().view(torch.uint8)
    if bits==4:
        q = (q[:,:,:4]&15) | (q[:,:,4:]<<4)
    return q.flatten(),step


def _size(n,k,bits):
    return ((n+7)//8)*((k+15)//16)*16*bits


class NativeProjection(nn.Module):
    """Compile an independent three-tensor IOProjection into a CPU kernel.

    Factor weights are rounded once to 4 or 8 bits per entry. Input rows are
    dynamically quantized to int8. Intermediate rows use hidden_bits. The
    original layer and optimizer remain untouched. Supports unsliced calls.
    """
    @torch.no_grad()
    def __init__(self,layer,*,weight_bits=8,hidden_bits=8,scalar=False):
        super().__init__()
        if (type(layer) is not IOProjection or layer.down is None or layer.parts!=1 or
                any(t.device.type!="cpu" or t.dtype!=torch.float32 or not t.isfinite().all()
                    for t in layer.parameters())):
            raise ValueError("expected one finite CPU FP32 IOProjection with two factors")
        self.i,self.rank,self.o = layer.i,len(layer.down),layer.o
        self.weight_bits,self.hidden_bits = index(weight_bits),index(hidden_bits)
        if (self.weight_bits not in (4,8) or self.hidden_bits not in (4,8) or
                not all(1<=d<=131056 for d in (self.i,self.rank,self.o))):
            raise ValueError("use 4 or 8 bits, and widths from 1 to 131056")
        self.scalar = bool(scalar)
        for name in ("down","up"):
            q,s = _pack(getattr(layer,name),self.weight_bits)
            self.register_buffer(name,q)
            self.register_buffer(name+"_step",s)
        self.register_buffer("bias",layer.bias.detach().contiguous().clone())
        self.eval()

    @property
    def nbytes(self):
        return sum(t.numel()*t.element_size() for t in self.buffers())

    def forward(self,x):
        if self.training or (torch.is_grad_enabled() and x.requires_grad):
            raise RuntimeError("native factors are inference-only")
        if (x.layout!=torch.strided or x.device.type!="cpu" or x.dtype!=torch.float32 or not x.ndim
                or x.shape[-1]!=self.i or not x.numel()):
            raise ValueError("expected nonempty CPU FP32 input of matching width")
        k,h,n,b = self.i,self.rank,self.o,self.weight_bits
        rows = x.numel()//k
        if (rows>2147483647 or b not in (4,8) or self.hidden_bits not in (4,8)
                or not all(1<=d<=131056 for d in (k,h,n))):
            raise ValueError("invalid shape or quantization")
        raw = (self.down,self.down_step,self.up,self.up_step,self.bias)
        sizes = (_size(h,k,b),h,_size(n,h,b),n,n)
        for i,t in enumerate(raw):
            dtype = torch.uint8 if i in (0,2) else torch.float32
            if (t.layout!=torch.strided or t.device.type!="cpu" or t.dtype!=dtype or t.numel()!=sizes[i] or
                    not t.is_contiguous() or t.is_neg()):
                raise ValueError("invalid native weights, check CPU layout and precision")
        x = x.resolve_neg().contiguous()
        out = x.new_empty((*x.shape[:-1],n))
        code = _lib(self.scalar).wittstep_factors(
            x.data_ptr(),rows,k,h,n,*(t.data_ptr() for t in raw),out.data_ptr(),b,self.hidden_bits)
        if code==2:
            raise ValueError("nonfinite input or bottleneck")
        if code:
            raise RuntimeError(f"native factors execution failed with code {code}")
        return out


def native_model(model,**options):
    """Convert eligible unsliced factor pairs in a separate model copy."""
    candidates = [m for m in model.modules() if type(m) is IOProjection and
                  m.down is not None and m.parts==1]
    if not candidates:
        raise ValueError("no eligible factor pairs")
    replacements = {id(m):NativeProjection(m,**options) for m in candidates}
    return deepcopy(model,replacements).eval()

@torch.no_grad()
def mixed_native_model(model,probe,*,budget=None,rows=64):
    """Select four- or eight-bit weights per layer under a byte ceiling.

    Use an eval-mode model. probe(copy) visits all eligible layers once on a
    training-only input. Activations use int8 throughout. The default ceiling
    is halfway between the two uniform packed sizes. The budget covers all
    native weight and scale buffers, including output biases and padding.
    Returns a new inference model and a record of all choices and costs.
    """
    from wittpath.budget import allocate_blocks

    rows = index(rows)
    if rows<1 or any(m.training for m in model.modules()):
        raise ValueError("positive row count and eval mode required")
    target = deepcopy(model)
    layers = {k:m for k,m in target.named_modules()
              if type(m) is IOProjection and m.down is not None and m.parts==1}
    if not layers:
        raise ValueError("no eligible factor pairs")
    errors,units,fixed,options = {},{},{},{}

    def capture(k):
        def evaluate(m,inputs):
            if k in errors:
                raise ValueError("expected one calibration call per projection")
            x = inputs[0].reshape(-1,m.i)
            if not len(x):
                raise ValueError("empty calibration input")
            idx = torch.linspace(0,len(x)-1,min(rows,len(x))).long()
            z = x.index_select(0,idx)
            ref = F.linear(F.linear(z,m.down),m.up,m.bias).double()
            norm = ref.square().sum().clamp_min(1e-30)
            table = {bits:NativeProjection(m,weight_bits=bits) for bits in (4,8)}
            options[k] = table
            errors[k] = {bits:float((layer(z).double()-ref).square().sum()/norm)
                         for bits,layer in table.items()}
            units[k] = (table[8].nbytes-table[4].nbytes)//4
            fixed[k] = table[4].nbytes-4*units[k]
        return evaluate

    hooks = [m.register_forward_pre_hook(capture(k)) for k,m in layers.items()]
    try:
        probe(target)
    finally:
        for h in hooks:
            h.remove()
    if set(errors)!=set(layers):
        raise ValueError("probe missed one or more eligible factors")
    ceiling = sum(fixed.values())+6*sum(units.values()) if budget is None else index(budget)
    plan = allocate_blocks(errors,units,dict.fromkeys(layers,0),ceiling,biases=fixed)
    report = dict(budget=ceiling,packed_bytes=plan.parameters,choices=plan.ranks,
                  cost_per_bit=units,overhead=fixed,errors=errors,loss=plan.loss)
    selected = {id(layers[k]):options[k][b] for k,b in plan.ranks.items()}
    return deepcopy(target,selected),report
