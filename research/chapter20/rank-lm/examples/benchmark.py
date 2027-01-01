"""Isolated CPU timings. Run only after training has finished."""
import platform
from statistics import median
from time import perf_counter_ns
import torch
from torch.nn import functional as F
from wittrank import LanguageModel
from wittrank.corpus import Corpus
from examples.train import VARIANTS


def measure(f,repeats=9):
    f()
    start = perf_counter_ns()
    f()
    rounds = max(1,min(100,5_000_000//max(1,perf_counter_ns()-start)))
    samples = []
    for _ in range(repeats):
        start = perf_counter_ns()
        for _ in range(rounds):
            f()
        samples.append((perf_counter_ns()-start)/rounds/1e6)
    return median(samples)


@torch.no_grad()
def latency(m,src,prefix):
    m.prepare()
    return (measure(lambda: m(src[:1],prefix[:1])),
            measure(lambda: m(src,prefix)),
            measure(lambda: m.generate(src[:1])))


def train_ms(m,src,prefix,y):
    m.train()
    opt = torch.optim.AdamW(m.parameters(),lr=.0003,weight_decay=.01)
    def step():
        opt.zero_grad(set_to_none=True)
        loss = F.cross_entropy(m(src,prefix).flatten(0,1),y.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        opt.step()
    return measure(step,15)


def run():
    torch.set_num_threads(1)
    print(platform.python_version(),platform.machine(),"torch",torch.__version__,
          "CPU threads",torch.get_num_threads(),"float32")
    print("ms, forward_1 forward_16 generate_32_cached_1 train_step_16")
    c = Corpus()
    data = c.batch(16,torch.Generator().manual_seed(42))
    src,tgt = data[:2]
    for name in VARIANTS:
        m,_ = LanguageModel.load(f"dist/{name}-35.pt")
        timings = latency(m,src,tgt)
        print(name,*(f"{ms:.5f}" for ms in (*timings,train_ms(m,*data))),flush=True)
    print("Costs of exporting a fixed model to dense weights")
    for name in ("r8","joint8","jointFixed"):
        m,_ = LanguageModel.load(f"dist/{name}-35.pt")
        dense = m.dense()
        print(name,"pack",round(measure(m.dense),5),"dense inference",
              *(round(t,5) for t in latency(dense,src,tgt)))


if __name__=="__main__":
    run()
