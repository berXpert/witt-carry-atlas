import io
import unittest

import torch
from wittrank import Config, LanguageModel

from witttree.recovery import RecoveredLM


class RecoveryTests(unittest.TestCase):
    def test_round_trip_with_per_weight_ranks(self):
        with torch.random.fork_rng(devices=[]):
            torch.manual_seed(35)
            source = LanguageModel(Config(width=16,vocab=4,context=4))
        # The two projections within self-attention need distinct levels.
        with torch.no_grad():
            qkv,out = source.layers[2].qkv,source.layers[2].out
            qkv.blocks.zero_()
            out.blocks.zero_()
            qkv.blocks[0,0,0,8] = out.blocks[0,0,0,4] = 1.
        m = RecoveredLM.from_dense(source,(4,)*5,(1,)*5)
        self.assertEqual(m.layout["2.qkv"],{2:1})
        self.assertEqual(m.layout["2.out"],{4:1})
        x = torch.arange(4)[None]
        stream = io.BytesIO()
        m.save(stream,"abcd")
        stream.seek(0)
        loaded,alphabet = RecoveredLM.load(stream)
        self.assertEqual(alphabet,"abcd")
        self.assertEqual(m.layout,loaded.layout)
        torch.testing.assert_close(loaded(x,x),m(x,x),rtol=0,atol=0)
        with self.assertRaises(ValueError):
            RecoveredLM.from_dense(m,(4,)*5,(1,)*5)


if __name__=="__main__":
    unittest.main()
