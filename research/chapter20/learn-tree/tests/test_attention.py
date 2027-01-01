"""Dense-reference, causal safety and activation-dependence checks."""
import unittest

import torch
from torch.nn import functional as F
from wittrank import Config, LanguageModel
from witttree.model import TreeLM

from witthier.attention import hierarchical_attention, route_model, score_count


class RouteTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(105)
        torch.set_num_threads(1)

    def test_blocks_against_explicit_repeated_keys(self):
        # Compare with a slower ordinary softmax after filling unopened
        # token slots with a copy of their block mean, including the tail.
        for length in (11, 12):
            q = torch.randn(1, 1, 7, 3, dtype=torch.float64, requires_grad=True)
            k = torch.randn(1, 1, length, 3, dtype=torch.float64, requires_grad=True)
            v = torch.randn(1, 1, length, 5, dtype=torch.float64, requires_grad=True)
            blocks = list(zip(k[0,0].split(3), v[0,0].split(3)))
            for r in (0, 1, 2, 4):
                got = hierarchical_attention(q,k,v,block=3,refine=r)
                want = []
                for x in q[0,0]:
                    log_mass = [(x @ a.mean(0))/(3**.5) + x.new_tensor(len(a)).log()
                                for a,_ in blocks]
                    opened = torch.stack(log_mass).topk(r).indices.tolist()
                    z = []
                    for i, (a,b) in enumerate(blocks):
                        z.append((a,b) if i in opened else
                                 (a.mean(0).expand_as(a),b.mean(0).expand_as(b)))
                    keys,vals = (torch.cat(col) for col in zip(*z))
                    want.append(((keys @ x)/(3**.5)).softmax(-1) @ vals)
                want = torch.stack(want)[None,None]
                torch.testing.assert_close(got, want)
                if r == 1:
                    for u,v_grad in zip(torch.autograd.grad(got.sum(), (q,k,v)),
                                        torch.autograd.grad(want.sum(), (q,k,v))):
                        torch.testing.assert_close(u,v_grad)

    def test_dynamic_opens_a_different_block(self):
        q = torch.tensor([1., -1.]).reshape(1,1,2,1)
        k = torch.tensor([1., 3., -1., -3.]).reshape(1,1,4,1)
        v = torch.tensor([0., 1., 3., 4.]).reshape(1,1,4,1)
        output = hierarchical_attention(q,k,v,block=2)
        first = hierarchical_attention(q,k,v,block=2,mode="static")
        last = hierarchical_attention(q,k,v,block=2,mode="static",cross=True)
        torch.testing.assert_close(output[:,:,0],first[:,:,0])
        torch.testing.assert_close(output[:,:,1],last[:,:,1])
        self.assertFalse(torch.allclose(output, first))
        self.assertFalse(torch.allclose(output, last))

    def test_salient_recovers_a_hidden_peak(self):
        q = torch.ones(1,1,1,1)
        k = torch.tensor([1.,1.,15.,-14.]).view(1,1,4,1)
        v = torch.tensor([0.,0.,1.,0.]).view_as(k)
        # The first block has the higher mean. The second holds the peak.
        full = F.scaled_dot_product_attention(q,k,v)
        routed = hierarchical_attention(q,k,v,block=2)
        guarded = hierarchical_attention(q,k,v,block=2,mode="salient")
        torch.testing.assert_close(full,guarded)
        self.assertGreater((routed-full).abs().item(),.5)
        self.assertEqual(score_count(32,mode="salient"),16)

    def test_constant_block_exactness_and_counts(self):
        q = torch.randn(2, 3, 9, 5)
        k = torch.randn(2, 3, 4, 5).repeat_interleave(3, 2)[:,:,:11]
        v = torch.randn(2, 3, 11, 5)
        ref = F.scaled_dot_product_attention(q,k,v)
        for mode in ("dynamic","static","salient"):
            for r in (0,1,2,4):
                torch.testing.assert_close(hierarchical_attention(q,k,v,block=3,refine=r,
                                                                   mode=mode),ref)
        self.assertEqual(score_count(32),12)
        self.assertEqual(score_count(32, refine=2),20)
        self.assertEqual(score_count(32, refine=4),32)
        self.assertEqual(score_count(31, block=1),31)
        with self.assertRaises(ValueError):
            hierarchical_attention(q,k,v,refine=-1)
        with self.assertRaises(ValueError):
            hierarchical_attention(q,k[:,:,:4],v)
        with self.assertRaises(ValueError):
            score_count(0)

    @torch.no_grad()
    def test_causal_logits_cached_decoder_and_unchanged_source(self):
        x = torch.randint(8,(2,7))
        y = torch.randint(8,(2,8))
        dense = LanguageModel(Config(width=16, context=8, vocab=8))
        tree = TreeLM(Config(width=16, context=8, vocab=8, groups=(2,)*5), ({2:2},)*5)
        for m in (dense.prepare(),tree.prepare()):
            ref = m(x,y)
            torch.testing.assert_close(route_model(m,block=2,refine=4)(x,y),ref)
            for mode in ("dynamic","static","salient"):
                routed = route_model(m, mode=mode, block=2, refine=1).prepare()
                self.assertEqual(set(m.state_dict()),set(routed.state_dict()))
                self.assertIsNot(routed.tokens.weight,m.tokens.weight)
                logits = routed(x,y)
                changed = y.clone()
                changed[:,3:] = (changed[:,3:]+1)%8
                torch.testing.assert_close(logits[:,:3],routed(x,changed)[:,:3])
                basis = routed.rotation()
                memory = routed.encode(x,basis)
                cache = ({},{})
                scores = torch.cat([routed.decode(y[:,i:i+1],memory,basis,cache,i)
                                    for i in range(8)],1)
                torch.testing.assert_close(logits,scores,rtol=1e-5,atol=3e-6)
                with self.assertRaises(ValueError):
                    routed.layers[0](memory,basis,causal=True)
            torch.testing.assert_close(m(x,y),ref)
