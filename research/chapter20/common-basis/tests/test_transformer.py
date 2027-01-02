"""Optional CPU controls for head layout, gradients, causality and recovery."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

try:
    import torch
    from wittcommon.transformer import Transformer
    from examples.train import data, translate, prefix
except ModuleNotFoundError as e:
    if e.name != "torch":
        raise
    torch = None


@unittest.skipUnless(torch,"optional PyTorch absent")
class NetworkTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(58)
        self.x = torch.randint(1,17,(3,8))
        self.t = prefix(translate(self.x))

    def test_export_and_recovery(self):
        for width,heads,groups in [(48,3,4),(64,4,8),(32,1,2)]:
            m = Transformer(width,heads,groups).double().eval()
            dense = m.dense()
            self.assertIsNone(dense.fixed)
            self.assertIsNone(dense.raw)
            p = dense.compress(tol=1e-10)
            self.assertEqual(p.g,groups)
            self.assertLess(max(p.residuals),1e-10)
            for a,b in zip(m.weights(),p.weights()):
                torch.testing.assert_close(a,b,rtol=1e-10,atol=1e-10)
            # Cross attention with unequal source and target lengths.
            ref = m(self.x,self.t[:,:5])
            for net in (dense,p):
                torch.testing.assert_close(net(self.x,self.t[:,:5]),ref,rtol=1e-10,atol=1e-10)
            with TemporaryDirectory() as d:
                path = Path(d)/"compact.pt"
                p.save_compact(path)
                restored = Transformer.load_compact(path)
                torch.testing.assert_close(restored(self.x,self.t[:,:5]),ref)

    def test_mask_and_cache(self):
        structured = Transformer(32,4,4).eval()
        for m in (structured,structured.dense(),structured.dense().compress()):
            other = self.t.clone()
            other[:,4:] = (other[:,4:]+1) % 17
            torch.testing.assert_close(m(self.x,self.t)[:,:4],m(self.x,other)[:,:4])
            torch.testing.assert_close(m.generate_cached(self.x),m.generate(self.x))
            rot = m.rotation()
            memory = m.encode(self.x,rot)
            for j,aux in [(1,None),(2,memory)]:
                layer = m.attention[j]
                state = None
                tokens = torch.randn(3,6,32)
                for i in range(6):
                    y,state = layer.step(tokens[:,i:i+1],rot,state,aux)
                    full = layer(tokens[:,:i+1],rot,aux,causal=aux is None)
                    torch.testing.assert_close(y,full[:,-1:])
                    self.assertEqual(state[0].shape[2],i+1 if aux is None else 8)

    def test_learning_and_refusal(self):
        m = Transformer(32,4,4)
        m(self.x,self.t).square().mean().backward()
        for p in m.parameters():
            self.assertTrue(torch.isfinite(p.grad).all())
            self.assertGreater(p.grad.norm(),0.)
        self.assertIsNone(Transformer(32,4).compress())
        dense = m.dense()
        with torch.no_grad():
            dense.attention[2].out[0,1] += .2
        self.assertIsNone(dense.compress())
        with self.assertRaises(ValueError):
            Transformer(32,3,4)

    def test_unseen_split(self):
        train,test = data(35,300)
        pool = set(map(tuple,train.reshape(-1,8).tolist()))
        held = set(map(tuple,test.tolist()))
        self.assertEqual(len(held),512)
        self.assertTrue(pool.isdisjoint(held))
