"""Small independent checks. No corpus, pyarrow, or upstream nanochat needed."""
import unittest
import torch
from examples.long_text import LongCorpus,N,SPAN
from examples.long_report import count


def fixture():
    c = LongCorpus.__new__(LongCorpus)
    c.span = SPAN
    c.streams = {"valid":torch.arange(SPAN*(N+1)+17),
                 "test":torch.arange(SPAN*(2*N+3)+9)+10**6,
                 "train":torch.arange(2048)+10**7}
    return c


class CorpusChecks(unittest.TestCase):
    def test_eval_panels(self):
        c = fixture()
        for split in ("valid","test"):
            stream = c.streams[split]
            starts = c.starts(split)
            self.assertEqual(len(starts),N)
            self.assertTrue((starts[1:]-starts[:-1]>=SPAN).all())
            self.assertEqual(starts[0],0)
            self.assertEqual(starts[-1],(len(stream)//SPAN-2)*SPAN)
            x,y = (torch.cat(arrays) for arrays in zip(*c.batches(split,7)))
            self.assertEqual(x.shape,(N,2*SPAN-1))
            self.assertEqual(y.shape,(N,SPAN))
            self.assertTrue(torch.equal(x[:,SPAN:],y[:,:-1]))
            self.assertTrue(torch.equal(x[:,0],stream[starts]))
            self.assertTrue(torch.equal(y[:,-1],stream[starts+2*SPAN-1]))
            self.assertTrue(torch.equal(y[:,0],x[:,SPAN-1]+1))
            self.assertEqual(y.unique().numel(),N*SPAN)

    def test_no_train_overlap(self):
        c = fixture()
        x,y = c.batch(4,torch.Generator().manual_seed(1))
        self.assertGreater(x.min(),c.streams["test"].max())
        self.assertGreater(y.min(),c.streams["test"].max())
        with self.assertRaises(ValueError):
            c.starts("train")
        c.streams["valid"] = c.streams["valid"][:-SPAN]
        with self.assertRaises(ValueError):
            c.starts("valid")

    def test_count(self):
        layer_names = ["attn.c_q","attn.c_k","attn.c_v","attn.c_proj","mlp.c_fc","mlp.c_proj"]
        ranks = {f"transformer.h.{b}.{k}":128 for b in range(6) for k in layer_names}
        block = 512*(9+128*(4*2+2*5))
        plan = dict(loss=.08,ranks=ranks,per_block={str(i):block for i in range(6)},
                    parameters=block*6)
        self.assertAlmostEqual(count(plan),1/3)
        plan["parameters"] += 1
        with self.assertRaises(AssertionError):
            count(plan)
