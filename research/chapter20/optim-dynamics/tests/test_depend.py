"""Finite structural enumeration plus independent forwards and gradients."""
from importlib.util import find_spec
from itertools import product
import unittest

import torch

from wittdyn.depend import dependency_plan, RowProgram


class DependencyTests(unittest.TestCase):
    def test_all_subsets(self):
        for widths in product((-1,0,1,2), repeat=3):
            for mask in range(1,32):
                out = [i for i in range(5) if mask & (1 << i)]
                d = dependency_plan(5, out, widths)
                live = set(out)
                for j in reversed(range(3)):
                    self.assertEqual(tuple(sorted(live)), d.layers[j+1])
                    width = widths[j]
                    live |= {k for k in range(5) for q in live
                             if k <= q and (width < 0 or q-k <= width)}
                self.assertEqual(tuple(sorted(live)), d.layers[0])
                live |= {i-1 for i in live if i}
                self.assertEqual(tuple(sorted(live)), d.embeddings)

    def test_invalid(self):
        for p,w in [([], [1]), ([-1], [1]), ([2], [1]), ([0], []),
                    ([0], [-2]), ([True], [2]), ([1.0], [1]),
                    (torch.tensor([False, True]), [2])]:
            with self.assertRaises((TypeError,ValueError)):
                dependency_plan(2,p,w)
        with self.assertRaises(ValueError):
            dependency_plan(1,[0],[0])

    def test_islands(self):
        d = dependency_plan(100, (64,4,64), (1,2))
        self.assertEqual(d.positions,(64,4,64))
        self.assertEqual(d.layers,((1,2,3,4,61,62,63,64),(2,3,4,62,63,64),(4,64)))
        self.assertEqual(d.embeddings,(0,1,2,3,4,60,61,62,63,64))
        full = dependency_plan(100,(12,93), (2,-1))
        self.assertEqual(full.layers[:-1],(tuple(range(94)),)*2)


@unittest.skipUnless(find_spec("nanochat"), "supply the optional pinned nanochat source")
class ExecutionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from nanochat.gpt import COMPUTE_DTYPE
        if COMPUTE_DTYPE != torch.float32:
            raise unittest.SkipTest("these tests need NANOCHAT_DTYPE=float32")

    def setUp(self):
        from nanochat.gpt import GPT, GPTConfig
        torch.manual_seed(918)
        config = GPTConfig(sequence_len=24, n_layer=4, n_embd=32,
                           n_head=4, n_kv_head=2, vocab_size=55)
        self.model = m = GPT(config)
        m.init_weights()
        # Exercise every path. Fresh nanochat zeros these residual branches.
        with torch.no_grad():
            m.smear_lambda.fill_(.55)
            for b in m.transformer.h:
                b.mlp.c_proj.weight.normal_(std=.05)
                b.attn.c_proj.weight.normal_(std=.05)
            m.lm_head.weight.normal_(std=.03)
        self.ids = torch.randint(55,(2,23))

    def compare(self, p, widths):
        m, ids = self.model, self.ids
        m.window_sizes = [(w,0) for w in widths]
        with torch.inference_mode():
            program = RowProgram(m,23,p)
        expected = m(ids)[:,tuple(p)]
        actual = program(ids)
        self.assertEqual(actual.shape,(2,len(p),55))
        torch.testing.assert_close(actual,expected,atol=2e-6,rtol=1e-5)
        coeff = torch.randn_like(expected)
        def grad(z):
            return torch.autograd.grad((z*coeff).sum(),tuple(m.parameters()))
        for a,b in zip(grad(expected),grad(actual),strict=True):
            torch.testing.assert_close(a,b,atol=2e-5,rtol=1e-4)
        # Unselected positions beyond the dependency set can change freely.
        keep = set(program.plan.embeddings)
        outside = [i for i in range(23) if i not in keep]
        changed = ids.clone()
        changed[:,outside] = (changed[:,outside]+1)%55
        self.assertTrue(torch.equal(expected, m(changed)[:,tuple(p)]))

    def test_sparse_rotary_and_gqa(self):
        self.compare([22,0,10,22], (1,2,1,1))
        self.compare([17,5,10], (-1,0,1,2))
        self.compare([17,5,10], (0,0,0,0))
        self.compare([10,16], (3,2,3,-1))

    def test_singletons_and_suffix(self):
        self.compare([0], (1,1,1,1))
        self.compare([22], (0,1,1,2))
        self.compare(range(10,23), (24,24,24,24))
        self.compare(range(23), (24,24,24,24))

    def test_reject_unsafe_execution(self):
        m, x = self.model, self.ids
        program = RowProgram(m,23,[1])
        with self.assertRaises(ValueError):
            program(x[:,:4])
        with self.assertRaises(ValueError):
            RowProgram(m, m.cos.size(1)+1, [1])
        with self.assertRaises(TypeError):
            program(x.float())
        with self.assertRaises(TypeError):
            RowProgram(torch.nn.Identity(),23,[1])
        with self.assertRaises(TypeError), torch.autocast("cpu"):
            program(x)
        handle = m.register_forward_hook(lambda *args: None)
        with self.assertRaises(TypeError):
            program(x)
        handle.remove()
        m.window_sizes[0] = (5,0)
        with self.assertRaises(ValueError):
            program(x)
        m.window_sizes[0] = (1,1)
        with self.assertRaises(ValueError):
            RowProgram(m,23,[1])
        m.window_sizes[0] = (24,0)
        m.transformer.h[1].mlp = torch.nn.Identity()
        with self.assertRaises(ValueError):
            program(x)
        with self.assertRaises(TypeError):
            RowProgram(m,23,[1])

    def test_factorized_mlp(self):
        from wittalgebra.observe import IOProjection
        def draw(*shape):
            return torch.randn(shape)*.02
        for b in self.model.transformer.h:
            b.mlp.c_fc = IOProjection(draw(8,32),draw(128,8),draw(128))
            b.attn.c_proj = IOProjection(draw(12,32),draw(32,12),draw(32))
        self.compare([5,20,13], (2,1,0,0))

    def test_calibration_only_reads_gradients(self):
        from wittdyn.depend import calibrate_suffix
        m, x = self.model, self.ids
        pos = [22,18,22]
        target = x[:,:3]
        m.smear_lambda.grad = torch.ones_like(m.smear_lambda)
        program = calibrate_suffix(m,x,pos,target)
        self.assertTrue(torch.equal(m.smear_lambda.grad,torch.ones_like(m.smear_lambda)))
        self.assertIsNone(m.lm_head.weight.grad)
        self.assertIn(program.span,(5,10,20,23))
        full, selected = m(x)[:,pos], program(x)
        self.assertTrue(torch.equal(full,selected))
        def grad(z):
            loss = torch.nn.functional.cross_entropy(z.flatten(0,1),target.flatten())
            return torch.autograd.grad(loss,tuple(m.parameters()))
        for a,b in zip(grad(full),grad(selected),strict=True):
            self.assertTrue(torch.equal(a,b))
        with self.assertRaises(ValueError):
            program(x[:1])
        with self.assertRaises(ValueError):
            calibrate_suffix(m,x,pos,x[:,:2])
        with self.assertRaises(ValueError), torch.no_grad():
            calibrate_suffix(m,x,pos,target)
        self.assertEqual(calibrate_suffix(m,x,[0],x[:,:1]).span,23)
