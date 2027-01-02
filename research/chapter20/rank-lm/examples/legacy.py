"""Independent control using the original wittcommon dense attention implementation."""
import torch
from examples.benchmark import measure
from wittrank import LanguageModel, Corpus


def legacy_generate(m,src):
    # The earlier synthetic demo used BOS. Use the last source character here.
    memory = m.encode(src,None)
    token = src[:,-1:]
    past = cross = None
    output = []
    for i in range(src.shape[1]):
        x = m.tokens(token) + m.target_pos[i]
        y,past = m.attention[1].step(m.norms[3](x),None,past)
        x = x+y
        y,cross = m.attention[2].step(m.norms[4](x),None,cross,memory)
        x = x+y
        x = x+m.ff[1](m.norms[5](x))
        token = m.readout(m.norms[6](x)).argmax(-1)
        output.append(token)
    return torch.cat(output,dim=1)


@torch.no_grad()
def run():
    torch.set_num_threads(1)
    c = Corpus()
    src,prefix,_ = c.batch(16,torch.Generator().manual_seed(42))
    print("paired replay of dense and structured paths using standard contiguous dense weights")
    print("seed width backend forward1 forward16 cached1 ms")
    for size in ("","wide-"):
        for seed in (35,58,81):
            a,_ = LanguageModel.load(f"dist/{size}dense-{seed}.pt")
            b,_ = LanguageModel.load(f"dist/{size}joint8-{seed}.pt")
            dense = a.to_wittcommon()
            torch.testing.assert_close(a(src,prefix),dense(src,prefix))
            assert torch.equal(a.generate(src[:1]),legacy_generate(dense,src[:1]))
            torch.testing.assert_close(b(src,prefix),b.to_wittcommon()(src,prefix),
                                       rtol=1e-4,atol=1e-4)
            for m in ((dense,b) if seed%2 else (b,dense)):
                decode = (lambda: legacy_generate(m,src[:1])) if m is dense else (
                    lambda: m.generate(src[:1]))
                print(seed,a.config.width,"dense" if m is dense else "joint",
                      measure(lambda: m(src[:1],prefix[:1])),
                      measure(lambda: m(src,prefix)),measure(decode),flush=True)


if __name__=="__main__":
    run()
