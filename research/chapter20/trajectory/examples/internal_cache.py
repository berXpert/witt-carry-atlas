"""Capture the final Qwen3 SwiGLU output and residual on a pinned llama.cpp build."""
from contextlib import closing
import ctypes as c
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import llama_cpp as ll
from llama_cpp import _internals as internals
import numpy as np
import torch

BASE = Path("dist/internal")
RECORD = Path("results/internal-cache.json")
TAG = "4b-instruct-2507-q4_K_M"
DIGEST = "sha256:85e4a5b7b8ef0e48af0e8658f5aaab9c2324c76c1641493f4d1e25fce54b18b9"
SOURCE = "86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed"


def locate():
    root = Path.home()/".ollama/models"
    record = json.loads((root/"manifests/registry.ollama.ai/library/qwen3"/TAG).read_text())
    model, = [x for x in record["layers"] if x["mediaType"]=="application/vnd.ollama.image.model"]
    path = root/"blobs"/model["digest"].replace(":","-")
    if model["digest"]!=DIGEST or path.stat().st_size!=model["size"]:
        raise ValueError("unexpected model")
    return path


def windows():
    raw = Path("dist/shakespeare.txt").read_bytes()
    assert sha256(raw).hexdigest()==SOURCE
    text = raw.decode()
    a,b = len(text)*9//10,len(text)*19//20
    def select(block,count):
        starts = np.linspace(0,len(block)-320,count,dtype=int)
        eligible = [j for j in range(0,len(block)-319,320) if all(abs(j-i)>=320 for i in starts)]
        return [block[eligible[i]:eligible[i]+320] for i in np.linspace(0,len(eligible)-1,4*count,dtype=int)]
    return {"train":select(text[:a],24),"valid":select(text[a:b],6),"test":select(text[b:],8)}


class Capture:
    """Copy only two graph tensors, checking their storage and element counts."""
    def __init__(self):
        if ll.__version__!="0.3.38":
            raise ValueError("tested with llama-cpp-python 0.3.38 on macOS Metal only")
        self.lib = c.CDLL(str(Path(ll.__file__).parent/"lib/libggml-base.dylib"))
        for attr,ret,params in (("ggml_get_name",c.c_char_p,[c.c_void_p]),
                                ("ggml_nbytes",c.c_size_t,[c.c_void_p]),
                                ("ggml_nelements",c.c_int64,[c.c_void_p]),
                                ("ggml_is_contiguous",c.c_bool,[c.c_void_p]),
                                ("ggml_backend_tensor_get",None,[c.c_void_p,c.c_void_p,c.c_size_t,c.c_size_t])):
            f = getattr(self.lib,attr)
            f.restype = ret
            f.argtypes = params
        self.handle = ll.ggml_backend_sched_eval_callback(self.callback)
        self.widths = {b"ffn_swiglu-35":9728,b"l_out-35":2560}
        self.begin(0)

    def begin(self,n):
        self.n = n
        self.data = {}
        self.error = None

    def callback(self,t,ask,user):
        try:
            name = self.lib.ggml_get_name(t)
            if ask:
                return name in self.widths
            count = self.lib.ggml_nbytes(t)
            width = self.widths[name]
            if (count!=self.lib.ggml_nelements(t)*4 or count!=self.n*width*4
                    or not self.lib.ggml_is_contiguous(t) or name in self.data):
                raise ValueError("unexpected Qwen3 activation layout")
            out = np.empty((self.n,width),dtype=np.float32)
            self.lib.ggml_backend_tensor_get(t,out.ctypes.data,0,count)
            if not np.isfinite(out).all():
                raise ValueError("nonfinite Qwen3 features")
            self.data[name] = torch.from_numpy(out)
            return True
        except Exception as e:
            self.error = e
            return False

    def tensors(self):
        if self.error:
            raise self.error
        if self.data.keys()!=self.widths.keys():
            raise RuntimeError("missing graph callback")
        return tuple(self.data[k] for k in self.widths)


def open_model():
    return ll.Llama(model_path=str(locate()),n_ctx=256,n_batch=256,n_ubatch=256,n_threads=1,
                    n_threads_batch=1,n_gpu_layers=-1,embedding=False,logits_all=True,
                    flash_attn=True,verbose=False)


def attach(lm,capture):
    lm.context_params.cb_eval = capture.handle
    lm._ctx = internals.LlamaContext(model=lm._model,params=lm.context_params,verbose=False)
    return closing(lm._ctx)


@torch.no_grad()
def collect():
    torch.set_num_threads(1)
    BASE.mkdir(exist_ok=True)
    start = perf_counter()
    capture = Capture()
    meta = dict(model=DIGEST,tag=TAG,source=SOURCE,version=ll.__version__,splits={})
    with closing(open_model()) as lm,attach(lm,capture):
        assert lm.n_vocab()==151936 and lm.n_embd()==2560
        meta["epsilon"] = float(lm.metadata["qwen3.attention.layer_norm_rms_epsilon"])
        for split,parts in windows().items():
            tokens = []
            data = []
            for j,part in enumerate(parts):
                ids = lm.tokenize(part.encode())
                assert len(ids)<=256 and lm.detokenize(ids)==part.encode()
                tokens.append(ids)
                capture.begin(len(ids))
                lm.reset()
                lm.eval(ids)
                x,h = capture.tensors()
                y = torch.tensor(ids[1:])
                z = torch.from_numpy(lm.scores[:len(y)])
                nll = z.logsumexp(1)-z.gather(1,y[:,None]).flatten()
                data.append((x[:-1],h[:-1],y,nll,z.argmax(1)))
                if j%20==0:
                    print(split,j,len(ids),round(perf_counter()-start,1),flush=True)
            rows = tuple(torch.cat(v) for v in zip(*data))
            torch.save(rows,BASE/(split+".pt"))
            x,h,y,nll,_ = rows
            meta["splits"][split] = dict(tokens=len(y),nll=float(nll.double().mean()),
                                         x_rms=float(x.square().mean().sqrt()),h_rms=float(h.square().mean().sqrt()),
                                         token_hash=sha256(json.dumps(tokens).encode()).hexdigest())
            print(split,meta["splits"][split],flush=True)
            del data,rows,x,h
    meta["seconds"] = perf_counter()-start
    RECORD.write_text(json.dumps(meta,indent=2)+"\n")


if __name__=="__main__":
    collect()
