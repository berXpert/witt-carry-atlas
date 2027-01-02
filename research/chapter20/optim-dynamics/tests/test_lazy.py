import unittest

import torch
from torch import nn

from wittdyn.lazy import LazyEmbeddings


class Dormancy(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(470)
        torch.set_num_threads(1)

    def trajectory(self,dtype,decay):
        model = nn.ModuleList([nn.Embedding(59,32),nn.Embedding(59,16),nn.Linear(48,7)]).to(dtype)
        from copy import deepcopy
        compact = deepcopy(model)
        betas = (.83,.971)
        kwargs = dict(lr=.003,betas=betas,weight_decay=decay,eps=3e-7)
        opt = torch.optim.AdamW(model.parameters(),**kwargs)
        controller = LazyEmbeddings(compact,betas=betas,weight_decay=decay,eps=3e-7)
        other = torch.optim.AdamW(controller.other_parameters,**kwargs)
        for j in range(22):
            ids = torch.tensor([[j,3,3],[0 if j in (0,15) else 9,35+j%4,46]])
            controller.prepare(ids)
            lr = 0. if j==7 else .001/(1+.05*j)
            xs = []
            for m,o in ((model,opt),(compact,other)):
                m.zero_grad(set_to_none=True)
                x = torch.cat([tbl(ids) for tbl in m[:2]],-1)
                xs.append(x)
                m[2](x).square().sum().backward()
                nn.utils.clip_grad_norm_(m.parameters(),.25)
                o.param_groups[0]["lr"] = lr
                o.step()
            controller.step(lr)
            self.assertTrue(torch.equal(*xs))
            if j in (8,21):
                states = controller.flush()
                for k in (0,1):
                    self.assertTrue(torch.equal(model[k].weight,compact[k].weight))
                    state = opt.state[model[k].weight]
                    for g,name in zip(states[str(k)],("exp_avg","exp_avg_sq")):
                        self.assertTrue(torch.equal(g,state[name]))
                self.assertTrue(torch.equal(model[2].weight,compact[2].weight))
                before = controller.work.copy()
                controller.flush()
                self.assertEqual(controller.work,before)
        self.assertGreater(controller.work["replayed"],0)

    def test_exact_reactivation_float32(self):
        self.trajectory(torch.float32,.04)

    def test_exact_reactivation_float64(self):
        self.trajectory(torch.float64,0.)

    def test_stale_weights_change_on_flush(self):
        m = nn.Embedding(29,16)
        ctrl = LazyEmbeddings(m)
        for j in range(8):
            x = torch.tensor([j])
            m.zero_grad()
            ctrl.prepare(x)
            m(x).sum().backward()
            ctrl.step(.002)
        w = m.weight.detach().clone()
        ctrl.flush()
        self.assertFalse(torch.equal(w[0],m.weight[0]))
        self.assertFalse(torch.equal(w[-1],m.weight[-1]))
        self.assertTrue(torch.equal(w[7],m.weight[7]))
        self.assertEqual(ctrl.work,dict(active=8,replayed=28,decay_only=196))

    def test_validate_sequence_and_support(self):
        m = nn.Embedding(33,16)
        ctrl = LazyEmbeddings(m)
        for idx in ([],[-1],[33],[1.]):
            with self.assertRaises(ValueError):
                ctrl.prepare(torch.tensor(idx))
        with self.assertRaises(ValueError):
            ctrl.step(.001)
        ctrl.prepare(torch.tensor([1]))
        with self.assertRaises(ValueError):
            ctrl.prepare(torch.tensor([2]))
        with self.assertRaises(ValueError):
            ctrl.flush()
        with self.assertRaises(ValueError):
            ctrl.step(.001)
        m(torch.tensor([2])).sum().backward()
        with self.assertRaises(ValueError):
            ctrl.step(.001)
        self.assertEqual(ctrl.history,[])
        m.zero_grad()
        m(torch.tensor([1])).sum().backward()
        ctrl.step(.001)
        ctrl.flush()

    def test_switch_to_ordinary_adamw(self):
        from copy import deepcopy
        a = nn.Embedding(53,32)
        b = deepcopy(a)
        ref = torch.optim.AdamW(a.parameters(),lr=.002)
        ctrl = LazyEmbeddings(b)
        for j in range(15):
            idx = torch.tensor([j*3,j%2,20])
            a.zero_grad()
            b.zero_grad()
            if j<10:
                ctrl.prepare(idx)
            elif j==10:
                dense = ctrl.as_adamw(.002)
            a(idx).square().mean().backward()
            b(idx).square().mean().backward()
            ref.step()
            if j<10:
                ctrl.step(.002)
            else:
                dense.step()
                self.assertTrue(torch.equal(a.weight,b.weight))
                for k,v in ref.state[a.weight].items():
                    self.assertTrue(torch.equal(v,dense.state[b.weight][k]))

    def test_ineligible_tables(self):
        m = nn.Embedding(19,32)
        for net in (nn.Sequential(m,m),nn.Sequential(m,nn.Embedding(7,32)),
                    nn.Embedding(17,23),nn.Linear(3,3),nn.Embedding(20,32,sparse=True),
                    nn.Embedding(29,16,max_norm=1),nn.Embedding(11,32).half()):
            with self.assertRaises(ValueError):
                LazyEmbeddings(net)


if __name__=="__main__":
    unittest.main()
