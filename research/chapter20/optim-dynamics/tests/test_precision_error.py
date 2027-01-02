import unittest
import torch
from wittalgebra.observe import IOProjection
from wittdyn.precision_error import packed_weight_error


class PackedWeightError(unittest.TestCase):
    def test_dense_reference(self):
        g = torch.Generator().manual_seed(206)
        d = torch.randn((7,11),generator=g)
        u = torch.randn((5,7),generator=g)
        layer = IOProjection(d,u,torch.zeros(5))
        for bits in (4,8):
            limit = 2**(bits-1)-1

            def q(w):
                step = w.abs().amax(1,keepdim=True)/limit
                return (w/step).round().double()*step.double()

            exact = u.double()@d.double()
            rounded = q(u)@q(d)
            norm,error = packed_weight_error(layer,weight_bits=bits)
            self.assertAlmostEqual(norm,float(exact.norm()),places=11)
            self.assertAlmostEqual(error,float((exact-rounded).norm()),places=11)
        with self.assertRaises(ValueError):
            packed_weight_error(layer,weight_bits=3)
        zero = IOProjection(d*0,u,torch.zeros(5))
        self.assertEqual(packed_weight_error(zero),(0.,0.))
