from copy import deepcopy
from unittest import TestCase

import torch
from torch import nn
from wittlearn.homogeneous import reparameterize_mlp_


class Hidden(nn.Module):
    def __init__(self,degree=2):
        super().__init__()
        self.a = nn.Linear(5,8,bias=False)
        self.b = nn.Linear(8,3,bias=False)
        self.degree = degree

    def forward(self,x):
        return self.b(self.a(x).relu().pow(self.degree))


def mse(m,batch):
    x,y = batch
    return (m(x)-y).square().mean()


def scores(m,data):
    grads = torch.stack([torch.cat([q.flatten() for q in torch.autograd.grad(
        mse(m,b),tuple(m.parameters()))]) for b in data])
    align = [(g*torch.cat([grads[:i],grads[i+1:]]).sum(0).sign()).sum() for i,g in enumerate(grads)]
    return dict(weights=sum(float(p.detach().square().sum()) for p in m.parameters()),
                sensitivity=float(grads.square().sum(1).mean()),
                alignment=float(torch.stack(align).mean()))


class TestHomogeneous(TestCase):
    def setUp(self):
        torch.manual_seed(19)
        self.data = [(torch.randn(5,5,dtype=torch.double),torch.randn(5,3,dtype=torch.double))
                     for _ in range(5)]
        self.model = Hidden().double().eval()

    def test_each_objective_against_explicit_gradients(self):
        for mode in ("sensitivity","weights","alignment"):
            m = deepcopy(self.model)
            for p in m.parameters():
                p.grad = torch.ones_like(p)
            src = scores(m,self.data)[mode]
            change = reparameterize_mlp_(m,[("a","b")],degree=2,objective=mode,
                                         calibration=self.data,loss=mse)
            dst = scores(m,self.data)[mode]
            torch.testing.assert_close(m(self.data[0][0]),self.model(self.data[0][0]))
            for p in m.parameters():
                torch.testing.assert_close(p.grad,torch.ones_like(p))
            self.assertAlmostEqual(change.before,src)
            self.assertAlmostEqual(change.after,dst)
            self.assertTrue(dst>src if mode=="alignment" else dst<src)

    def test_closed_form_and_bounds(self):
        m = self.model
        a,b = [w.detach().clone() for w in m.parameters()]
        unconstrained = (2*b.square().sum(0)/a.square().sum(1)).pow(1/6)
        t = unconstrained.clamp(1/1.01,1.01)
        r = reparameterize_mlp_(m,[("a","b")],degree=2,bound=1.01)
        torch.testing.assert_close(r.scales[0],t)
        torch.testing.assert_close(m.a.weight,a*t[:,None])
        torch.testing.assert_close(m.b.weight,b/t.square())
        self.assertEqual(r.batches,0)

    def test_degree_one_and_zeros(self):
        m = Hidden(degree=1).eval()
        x = self.data[0][0].float()
        with torch.no_grad():
            m.a.weight[1].zero_()
        old = m(x).clone()
        r = reparameterize_mlp_(m,[("a","b")],degree=1)
        self.assertEqual(float(r.scales[0][1]),1)
        torch.testing.assert_close(old,m(x))

    def test_alignment_stationary_point(self):
        from wittlearn.homogeneous import _choose
        a = torch.tensor([0.,2.,-2.,-1.,1.],dtype=torch.double)
        b = torch.tensor([0.,1.,-2.,1.,-1.],dtype=torch.double)
        scale,_,score = _choose(a,b,2,2,"alignment")
        self.assertEqual(scale[0].item(),1)
        self.assertAlmostEqual(scale[2].item(),.5**(1/3))
        u = torch.linspace(.5,2,5001,dtype=torch.double)[:,None]
        self.assertTrue((score+1e-12>=(a/u+b*u**2).amax(0)).all())

    def test_rejections_leave_parameters_intact(self):
        m = self.model
        original = deepcopy(m.state_dict())
        for kwargs in [dict(degree=-1),dict(degree=2,bound=.99),dict(degree=float("nan")),
                       dict(degree=2,objective="missing"),dict(degree=2,objective="sensitivity"),
                       dict(degree=2,objective="alignment",calibration=self.data[:1],loss=mse),
                       dict(degree=2,objective="sensitivity",calibration=self.data,
                            loss=lambda m,batch:mse(m,batch)*float("nan"))]:
            with self.assertRaises(ValueError):
                reparameterize_mlp_(m,[("a","b")],**kwargs)
        for pairs in [[],[("a","b"),("a","b")],[("b","a")]]:
            with self.assertRaises(ValueError):
                reparameterize_mlp_(m,pairs,degree=2)
        with self.assertRaises(ValueError):
            reparameterize_mlp_(m.train(),[("a","b")],degree=2)
        torch.testing.assert_close(original,m.state_dict())
