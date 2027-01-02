"""Offline synthetic example. Fit, reroute, verify, then pack between factors."""
import torch
from wittalgebra.observe import IOProjection
from wittpath import (discover,frame_model,install_,materialize,pack4,
                      select_path,simulate)


def main():
    torch.manual_seed(35)
    torch.set_num_threads(1)
    s = torch.exp2(torch.arange(-4,4).float())
    m = IOProjection(torch.randn(8,16)*s[:,None],torch.randn(20,8)/s,torch.zeros(20))
    ref = frame_model(m)
    batches = [torch.randn(32,16) for _ in range(15)]
    probe = batches[-1]
    def opt(model):
        return torch.optim.AdamW(model.parameters(),lr=.001)
    def update(model,optimizer,batch,j):
        optimizer.zero_grad(set_to_none=True)
        model(batch).square().mean().backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
        optimizer.step()
    trial = discover(ref,lambda t:t(probe),optimizer=opt(ref),horizons=(0,1,3),
                     advance=lambda t,o,j:update(t,o,batches[j-1],j))
    install_(ref,trial.values)
    export = materialize(ref)
    print("chosen scales",ref.scale.tolist())
    print("same prediction before learning",torch.equal(m(probe),export(probe)))
    choice = select_path(m,{"folded":export,"framed":ref},batches=batches,
                         optimizer=opt,advance=update,probe=lambda t:t(probe))
    print("mean squared relative update errors",choice.scores)
    assert choice.choice=="framed" and choice.scores["framed"]==0
    with torch.no_grad():
        x = batches[-2]
        baseline = m(x)
        with simulate(ref):
            out = ref(x)
        h = x@export.down.T
        packed = pack4(h)
        torch.testing.assert_close(packed.unpack()@export.up.T+export.bias,out)
        with simulate(frame_model(m)) as stock:
            def gap(y):
                return float((y-baseline).norm()/baseline.norm())
            print("4-bit relative errors before and after",gap(stock(x)),gap(out))
        print("bottleneck bytes before and after",4*h.numel(),packed.nbytes)


if __name__=="__main__":
    main()
