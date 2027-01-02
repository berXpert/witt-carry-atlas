from importlib.util import find_spec
import unittest

import torch
from wittlearn.scratch import build_factorized_nanochat, proportional_ranks, random_projection


class ScratchTests(unittest.TestCase):
    def test_budget_includes_bias(self):
        shapes = {j:t for j,t in enumerate([(192,192)]*16+[(192,768),(768,192)]*4)}
        for fraction,expected in ((.5,883968),(.25,441600)):
            budget = int(fraction*sum(i*o for i,o in shapes.values()))
            actual = proportional_ranks(shapes,budget)
            self.assertEqual(sum(actual[j]*(i+o)+o for j,(i,o) in shapes.items()),expected)
            self.assertTrue(all(0<r<=min(shapes[j]) and r%8==0 for j,r in actual.items()))
        self.assertEqual(proportional_ranks({"a":(6,5)},1000,step=2),{"a":4})
        for shapes,budget in (({},0),({"a":(1,1)},100),({"a":(24,24)},24*16)):
            with self.assertRaises(ValueError):
                proportional_ranks(shapes,budget)

    def test_scale_and_activation(self):
        gen = torch.Generator().manual_seed(35)
        p = random_projection(64,128,16,generator=gen,gain=.4)
        gram = torch.eye(16)*(.4*(128/16)**.5)
        torch.testing.assert_close(p.up.T@p.up,gram)
        torch.testing.assert_close(p.down@p.down.T,gram)
        self.assertAlmostEqual(float((p.up@p.down).detach().square().mean()),.4**2/64,places=7)
        r = random_projection(128,64,16,generator=gen,residual=True)
        self.assertEqual(float(r.up.detach().norm()),0.)
        torch.testing.assert_close(r.down@r.down.T,torch.eye(16)*8.)
        x = torch.randn(2,32,128,generator=gen)
        self.assertEqual(int(r(x).count_nonzero()),0)
        opt = torch.optim.AdamW(r.parameters())
        r(x).sum().backward()
        self.assertGreater(float(r.up.grad.norm()),0.)
        self.assertEqual(float(r.down.grad.norm()),0.)
        opt.step()
        opt.zero_grad()
        r(x).sum().backward()
        self.assertGreater(float(r.down.grad.norm()),0.)

    def test_residual_coordinates_control_first_gradient(self):
        unit,scaled = [random_projection(64,32,16,generator=torch.Generator().manual_seed(81),
                         method=mode,residual=True) for mode in ("unit","orthogonal")]
        torch.testing.assert_close(scaled.down,2*unit.down)
        x = torch.randn(3,64,generator=torch.Generator().manual_seed(35))
        torch.testing.assert_close(unit(x),scaled(x),rtol=0,atol=0)
        for m in (unit,scaled):
            m(x).sum().backward()
        torch.testing.assert_close(scaled.up.grad,2*unit.up.grad)
        self.assertGreater(float(scaled.up.grad.norm()),0.)

    def test_private_seed_and_rejections(self):
        for mode in ("iid","orthogonal","unit"):
            a,b = [random_projection(16,32,8,generator=torch.Generator().manual_seed(3),
                                     method=mode) for _ in range(2)]
            torch.testing.assert_close(a.down,b.down,atol=0,rtol=0)
        for options in (dict(rank=-1),dict(rank=20),dict(rank=8,gain=float("nan")),
                        dict(rank=8,method="invalid")):
            with self.assertRaises(ValueError):
                random_projection(16,32,generator=torch.Generator(),**options)

    @unittest.skipUnless(find_spec("nanochat"),"optional upstream nanochat")
    def test_no_dense_projection_storage_and_paired_start(self):
        from nanochat.gpt import GPT, GPTConfig, COMPUTE_DTYPE
        from torch.utils._python_dispatch import TorchDispatchMode
        from torch.utils._pytree import tree_flatten
        if COMPUTE_DTYPE!=torch.float32:
            self.skipTest("set NANOCHAT_DTYPE=float32")

        class Watch(TorchDispatchMode):
            def __init__(self):
                super().__init__()
                self.bad = []
            def __torch_dispatch__(self,func,types,args=(),kwargs=None):
                result = func(*args,**(kwargs or {}))
                for t in tree_flatten(result)[0]:
                    if (isinstance(t,torch.Tensor) and not t.is_meta
                            and tuple(t.shape) in ((192,192),(192,768),(768,192))):
                        self.bad.append((str(func),tuple(t.shape)))
                return result

        cfg = GPTConfig(sequence_len=64,vocab_size=65,n_layer=4,n_head=4,
                        n_kv_head=4,n_embd=192,window_pattern="L")
        for fraction,count in ((.5,934018),(.25,491650)):
            before = torch.get_rng_state()
            with Watch() as watch:
                model,ranks = build_factorized_nanochat(cfg,seed=81,fraction=fraction)
            self.assertEqual(watch.bad,[])
            self.assertTrue(torch.equal(before,torch.get_rng_state()))
            self.assertEqual(len(ranks),24)
            self.assertEqual(sum(p.numel() for p in model.parameters()),count)
            with torch.random.fork_rng(devices=[]):
                torch.random.default_generator.manual_seed(81)
                dense = GPT(cfg,pad_vocab_size_to=1)
                dense.init_weights()
            initial = model.state_dict()
            for k,v in dense.state_dict().items():
                if k.removesuffix(".weight") not in ranks:
                    torch.testing.assert_close(initial[k],v,atol=0,rtol=0)
            idx = torch.arange(32).view(1,32)
            torch.testing.assert_close(model(idx),dense(idx),atol=0,rtol=0)

    @unittest.skipUnless(find_spec("nanochat"),"optional upstream nanochat")
    def test_grouped_heads_and_reload(self):
        import tempfile
        from pathlib import Path
        from examples.model import GPTConfig,save_model,reload_model
        from nanochat.gpt import COMPUTE_DTYPE
        if COMPUTE_DTYPE!=torch.float32:
            self.skipTest("set NANOCHAT_DTYPE=float32")
        cfg = GPTConfig(sequence_len=16,vocab_size=32,n_layer=2,n_head=4,
                        n_kv_head=2,n_embd=64,window_pattern="L")
        model,ranks = build_factorized_nanochat(cfg,seed=3,step=4)
        idx = torch.arange(12).view(1,12)
        y = model(idx)
        y.sum().backward()
        torch.optim.AdamW(model.parameters()).step()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"example.pt"
            save_model(model,"temporary",path,ranks)
            result,_ = reload_model(path)
            torch.testing.assert_close(result(idx),model(idx),atol=0,rtol=0)
