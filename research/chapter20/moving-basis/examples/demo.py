"""Offline example of changing the latent basis while an affine map learns."""
import torch
from wittalgebra.observe import IOProjection
from wittmove import PairwiseBasis


def main():
    torch.set_num_threads(1)
    torch.manual_seed(35)
    model = IOProjection(torch.randn(6,32)*.2,torch.randn(24,6)*.2,torch.zeros(24))
    opt = torch.optim.AdamW(model.parameters(),lr=.01)
    controller = PairwiseBasis(model,opt,interval=10,angle=.08,cutoff=.02)
    data = torch.randn(1024,32)
    labels = data@torch.randn(32,6)@torch.randn(6,24)*.05
    probe = data[-128:]
    total = 0
    for j in range(100):
        indices = torch.randint(896,(64,))
        opt.zero_grad(set_to_none=True)
        (model(data[indices])-labels[indices]).square().mean().backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
        controller.observe()
        opt.step()
        with torch.no_grad():
            baseline = model(probe)
            event = controller.update()
            if event:
                current = model(probe)
                torch.testing.assert_close(current,baseline,atol=1e-5,rtol=1e-5)
                total += event["rotated"]
                print(j+1,"MSE",round(float((current-labels[-128:]).square().mean()),5),
                      "pairs changed",event["rotated"],"max shift",float((baseline-current).abs().max()))
    assert total>0
    print("additional optimizer history",controller.nbytes,"bytes")


if __name__=="__main__":
    main()
