"""Verify a trained adapter inside the live llama.cpp forward graph."""
import argparse
from contextlib import closing
import ctypes as c
import json
import math
from pathlib import Path
from time import perf_counter

import torch
from examples.internal_cache import BASE,Capture,attach,open_model,windows
from wittpath.internal import InternalAdapter


class WithAdapter(Capture):
    """Modify only the transient output of the last block before the final norm."""
    def __init__(self,model):
        super().__init__()
        self.model = model
        setter = self.lib.ggml_backend_tensor_set
        setter.argtypes = [c.c_void_p,c.c_void_p,c.c_size_t,c.c_size_t]
        setter.restype = None

    @torch.no_grad()
    def callback(self,t,ask,user):
        ok = super().callback(t,ask,user)
        if not ok or ask:
            return ok
        try:
            if self.lib.ggml_get_name(t)==b"l_out-35":
                delta = self.model(*self.tensors()).contiguous()
                if (delta.dtype!=torch.float32 or delta.device.type!="cpu"
                        or self.lib.ggml_nbytes(t)!=delta.numel()*4 or not delta.isfinite().all()):
                    raise ValueError("unexpected adapter output")
                self.lib.ggml_backend_tensor_set(t,delta.data_ptr(),0,delta.numel()*4)
            return True
        except Exception as e:
            self.error = e
            return False


@torch.no_grad()
def check(mode,seed):
    name = f"{mode}-{seed}"
    fit = json.loads(Path(f"results/internal-{name}.json").read_text())
    m = InternalAdapter(9728,2560,fit["rank"])
    m.load_state_dict(torch.load(BASE/(name+".pt"),weights_only=True))
    callback = WithAdapter(m)
    start = perf_counter()
    results = dict(seed=seed,mode=mode,step=fit["step"])
    with closing(open_model()) as lm,attach(lm,callback):
        for split in ("valid","test"):
            x,h,y,_,top = torch.load(BASE/(split+".pt"),weights_only=True,mmap=True)
            offset = 0
            changed = 0
            nll = 0.
            for part in windows()[split]:
                ids = lm.tokenize(part.encode())
                callback.begin(len(ids))
                lm.reset()
                lm.eval(ids)
                block,hidden = callback.tensors()
                target = torch.tensor(ids[1:])
                s = slice(offset,offset+len(target))
                torch.testing.assert_close(block[:-1],x[s])
                torch.testing.assert_close(hidden[:-1],h[s])
                torch.testing.assert_close(target,y[s])
                logits = torch.from_numpy(lm.scores[:len(target)])
                losses = logits.logsumexp(1)-logits.gather(1,target[:,None]).flatten()
                nll += float(losses.double().sum())
                changed += int((logits.argmax(1)!=top[s]).sum())
                offset += len(target)
            assert offset==len(y)
            nll /= offset
            delta = nll-math.log(fit[split+"_ppl"])
            assert abs(delta)<.005
            results[split] = dict(ppl=math.exp(nll),delta_nll=delta,changed=changed,tokens=offset)
            print(name,split,results[split],flush=True)
    results["seconds"] = perf_counter()-start
    Path(f"results/internal-live-{name}.json").write_text(json.dumps(results,indent=2)+"\n")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seed",type=int,default=104)
    cli.add_argument("--mode",choices=("fixed","pairs","small"),default="fixed")
    args = cli.parse_args()
    torch.set_num_threads(1)
    check(args.mode,args.seed)
