"""CPU AdamW with a calibrated evaluation order and optional 16-bit state."""
import ctypes as ct
from functools import lru_cache
from pathlib import Path
import platform
import subprocess
import tempfile
import math

import torch


@lru_cache(maxsize=1)
def _kernel():
    if platform.system() not in ("Darwin","Linux"):
        raise RuntimeError("requires a macOS or Linux CPU and a C++17 compiler")
    option = "-dynamiclib" if platform.system()=="Darwin" else "-shared"
    with tempfile.TemporaryDirectory(prefix="wittdyn-") as tmp:
        src = Path(__file__).with_suffix(".cpp")
        out = Path(tmp)/"update.so"
        subprocess.run(["c++","-std=c++17","-O3","-fPIC",option,"-ffp-contract=off",
                        "-fno-math-errno",str(src),"-o",str(out)],check=True)
        lib = ct.CDLL(str(out))
        lib.advance.argtypes = [ct.c_void_p]*4+[ct.c_int64,ct.c_int]+[ct.c_float]*4+[ct.c_int]
        lib.advance.restype = None
        lib.half_available.argtypes = []
        lib.half_available.restype = ct.c_int
        return lib


def _coefficients(lr,wd,t):
    return (1-lr*wd,-lr/(1-.9**t),math.sqrt(1-.999**t))


def _apply(p,g,m,v,coeff,mode,scale,program):
    dtype = torch.float32 if mode==0 else torch.float16
    for x,t in zip((p,g,m,v),(torch.float32,torch.float32,dtype,dtype)):
        if (x.dtype!=t or x.device.type!="cpu" or x.layout!=torch.strided
                or x.shape!=p.shape or not x.is_contiguous() or x.is_neg()):
            raise ValueError("expected contiguous CPU tensors with matching shapes and state precision")
    # Scalar tails can use a different addcmul operation on this backend.
    if mode==0 and p.numel()%16:
        decay,step,root = coeff
        p.mul_(decay)
        m.lerp_(g,1-.9)
        v.mul_(.999).addcmul_(g,g,value=1-.999)
        p.addcdiv_(m,(v.sqrt()/root).add_(1.e-8),value=step)
        return
    _kernel().advance(p.data_ptr(),g.data_ptr(),m.data_ptr(),v.data_ptr(),p.numel(),
                      mode,*coeff,scale,program)
    torch.autograd.graph.increment_version((p,m,v))


@lru_cache(maxsize=1)
@torch.no_grad()
def discover_program():
    """Find a native recurrence matching the local single-tensor AdamW.

    Test all four choices of separate multiply/add versus FMA on the first
    and second moments. No guarantee outside these shapes and this build.
    """
    gen = torch.Generator().manual_seed(1385)
    valid = set(range(4))
    for n in (64,384,2048,32768):
        p = torch.randn(n,generator=gen)
        m = torch.randn(n,generator=gen)*.013
        v = torch.rand(n,generator=gen)*.001
        opt = torch.optim.AdamW([p],lr=.00135,weight_decay=.01,foreach=False,fused=False)
        state = opt.state[p]
        state.update(step=torch.tensor(17.),exp_avg=m,exp_avg_sq=v)
        for j in range(18,23):
            p.grad = torch.randn(n,generator=gen)*.3
            trial = {k:(p.clone(),m.clone(),v.clone()) for k in valid}
            opt.step()
            for k,(a,b,c) in trial.items():
                _apply(a,p.grad,b,c,_coefficients(.00135,.01,j),0,1,k)
                if not (torch.equal(a,p) and torch.equal(b,m) and torch.equal(c,v)):
                    valid.remove(k)
    if not valid:
        raise RuntimeError("no matching native recurrence on this PyTorch/CPU build")
    return min(valid)


class StreamAdamW(torch.optim.Optimizer):
    """One-group CPU FP32 AdamW. Default betas, epsilon and ordinary dense gradients.

    Clip the global norm at 1 before step for compressed state. rms16 encodes
    8192*m and 8192*sqrt(v) as half. raw16 is an experimental negative control.
    The default fp32 mode uses ordinary PyTorch-compatible moment tensors.
    """
    def __init__(self,params,lr=.001,weight_decay=.01,*,storage="fp32"):
        if storage not in ("fp32","rms16","raw16"):
            raise ValueError("unknown state storage")
        if storage!="fp32" and not _kernel().half_available():
            raise RuntimeError("compiler has no native half support")
        self.program = discover_program()
        self._storage = storage
        super().__init__(params,dict(lr=lr,weight_decay=weight_decay,storage=storage))
        if len(self.param_groups)!=1:
            raise ValueError("supply one parameter group")
        self._check()

    def _check(self):
        group = self.param_groups[0]
        if not all(0<=group[k]<math.inf for k in ("lr","weight_decay")):
            raise ValueError("expected finite nonnegative rate and decay")
        if (group.get("betas",(.9,.999))!=(.9,.999) or group.get("eps",1e-8)!=1e-8
                or any(group.get(k) for k in ("amsgrad","maximize","differentiable","capturable"))):
            raise ValueError("only ordinary AdamW with default betas and epsilon is supported")
        if len({id(p) for p in group["params"]})!=len(group["params"]):
            raise ValueError("duplicate parameter")
        for p in group["params"]:
            if p.dtype!=torch.float32 or p.device.type!="cpu" or not p.is_contiguous() or p.is_neg():
                raise ValueError("expected contiguous CPU FP32 parameters")

    def load_state_dict(self,state_dict):
        if (len(state_dict["param_groups"])!=1 or
                state_dict["param_groups"][0].get("storage","fp32")!=self.param_groups[0]["storage"]):
            raise ValueError("state encoding or group count mismatch")
        super().load_state_dict(state_dict)
        group = self.param_groups[0]
        group.setdefault("storage","fp32")
        self._check()
        if group["storage"]!="fp32":
            for d in self.state.values():
                for name in ("exp_avg","exp_avg_sq"):
                    d[name] = d[name].half()

    @torch.no_grad()
    def as_torch(self):
        """Return ordinary AdamW on the same parameters with independent state.

        Decode compressed moments at the boundary. Subsequent torch updates
        retain FP32 state, so they can diverge from continued compression.
        """
        group = self.param_groups[0]
        out = torch.optim.AdamW(group["params"],lr=group["lr"],weight_decay=group["weight_decay"],
                                foreach=False,fused=False)
        for p,state in self.state.items():
            if not state:
                continue
            a = state["exp_avg"].float().clone()
            b = state["exp_avg_sq"].float().clone()
            if self._storage=="rms16":
                a.div_(8192.)
                b.div_(8192.).square_()
            out.state[p].update(step=state["step"].clone(),exp_avg=a,exp_avg_sq=b)
        return out

    @torch.no_grad()
    def step(self,closure=None):
        loss = None
        if closure is not None:
            with torch.enable_grad():
                loss = closure()
        if len(self.param_groups)!=1:
            raise ValueError("only one group is supported")
        group = self.param_groups[0]
        lr,wd = group["lr"],group["weight_decay"]
        if not (0<=lr<math.inf and 0<=wd<math.inf) or group["storage"]!=self._storage:
            raise ValueError("invalid learning rate, weight decay or state encoding")
        mode = ("fp32","rms16","raw16").index(group["storage"])
        dt = torch.float16 if mode else torch.float32
        coeffs = {}
        for p in group["params"]:
            if p.grad is None:
                continue
            state = self.state[p]
            if not state:
                state.update(step=torch.zeros((),dtype=torch.float32),
                             exp_avg=torch.zeros_like(p,dtype=dt),
                             exp_avg_sq=torch.zeros_like(p,dtype=dt))
            m,v = state["exp_avg"],state["exp_avg_sq"]
            t = int(state["step"].item())+1
            if t not in coeffs:
                coeffs[t] = _coefficients(lr,wd,t)
            _apply(p,p.grad,m,v,coeffs[t],mode,8192.,self.program)
            state["step"].fill_(t)
        return loss
