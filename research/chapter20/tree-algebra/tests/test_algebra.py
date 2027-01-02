"""Construct independent dense references, with different ranks, order and signs."""
import unittest

import numpy as np
import torch
from witthier.sketch import OrderedTree
from wittprobe import fit_products, peel, fit_ranked
from witttree import TreeProjection
from wittalgebra import (snapshot, Tree, factorize, compose, multiply, inverse,
                         inverse_diagonal, block_product, compress)


def planted(seed,ranks,order):
    n = len(order)
    gen = torch.Generator().manual_seed(seed)
    def rand(*shape):
        return torch.randn(*shape,generator=gen,dtype=torch.double)*.15
    blocks = rand(n//8,8,8)+2*torch.eye(8)
    edges = {}
    dense = torch.block_diag(*blocks)
    for h,r in ranks.items():
        s = n//h
        u,v = rand(h,s,r),rand(h,s,r)
        for j in range(h):
            i = j^1
            dense[j*s:(j+1)*s,i*s:(i+1)*s] = u[j]@v[i].T
        edges[h] = u,v
    native = torch.argsort(order)
    return Tree(blocks,edges,order),dense[native][:,native]


class Arithmetic(unittest.TestCase):
    def setUp(self):
        gen = torch.Generator().manual_seed(35)
        self.order = torch.randperm(64,generator=gen)
        self.x = torch.randn(2,3,64,generator=gen,dtype=torch.double)
        self.a,self.A = planted(5,{2:2,4:1,8:3},self.order)
        self.b,self.B = planted(17,{2:1,8:4},self.order)

    def close(self,x,y):
        torch.testing.assert_close(x,y,rtol=1e-10,atol=1e-10)

    def test_inverse_solve_determinant(self):
        for shift in (0.,.7):
            m = self.A+shift*torch.eye(64,dtype=torch.double)
            f = factorize(self.a,shift=shift)
            self.close(f.solve(self.x)@m.T,self.x)
            self.close(inverse(f)(self.x),f(self.x))
            self.close(inverse_diagonal(f),m.inverse().diagonal())
            self.close(inverse(self.a,shift=shift)(self.x),f(self.x))
            sign,log = torch.linalg.slogdet(m)
            self.assertEqual(f.sign,int(sign))
            self.assertAlmostEqual(f.logabsdet,float(log),places=10)

    def test_transpose_product_and_diagonal(self):
        self.close(self.a.T(self.x),self.x@self.A)
        self.close(self.a(self.x,transpose=True),self.x@self.A)
        for a,b,m in [(self.a,self.b,self.A@self.B),(self.b,self.a,self.B@self.A),
                      (self.a,self.a.T,self.A@self.A.T)]:
            local = block_product(a,b)
            self.close(local.diagonal(),m.diagonal())
            for op in (compose(a,b),local,local.as_tree(),multiply(a,b)):
                self.close(op(self.x),self.x@m.T)
                self.close(op(self.x[0,0]),self.x[0,0]@m.T)

    def test_realign(self):
        other = self.order.reshape(8,8)[[5,4,7,6,0,1,3,2]].roll(3,1).flatten()
        b,m = planted(8,{2:1,4:3,8:2},other)
        self.close(multiply(self.a,b)(self.x),self.x@m.T@self.A.T)
        self.close(compose(self.a,b)(self.x),self.x@m.T@self.A.T)
        c,n = planted(9,{2:1,4:2},other.roll(1))
        self.close(compose(self.a,c)(self.x),self.x@n.T@self.A.T)
        with self.assertRaisesRegex(ValueError,"partitions"):
            multiply(self.a,c)

    def test_rank_reduction(self):
        product = multiply(self.a,self.b)
        reference = self.A@self.B
        for cap in (0,1,4,None):
            small,report = compress(product,max_rank=cap,rtol=1e-3)
            dense = small(torch.eye(64,dtype=torch.double)).T
            self.assertAlmostEqual(report.frobenius_norm,float(reference.norm()),places=10)
            self.assertAlmostEqual(report.discarded_norm,float((dense-reference).norm()),places=10)
            if cap is None:
                self.assertLessEqual(report.relative_error,1e-3)
            else:
                self.assertTrue(all(r<=cap for r in small.ranks.values()))
        with self.assertRaises(ValueError):
            compress(product,max_rank=-1)

    def test_singular_and_indefinite(self):
        eye = torch.eye(2,dtype=torch.double).expand(2,2,2).clone()
        order = torch.arange(4)
        u = torch.eye(2,dtype=torch.double).expand(2,2,2)
        # A globally invertible exchange can have singular diagonal blocks.
        with self.assertRaisesRegex(ValueError,"leaf"):
            factorize(Tree(eye*0,{2:(u,u)},order))
        with self.assertRaisesRegex(ValueError,"coupling"):
            factorize(Tree(eye,{2:(u,u)},order))
        eye[0,0,0] = -2
        f = factorize(Tree(eye,{},order))
        self.assertEqual(f.sign,-1)
        self.assertAlmostEqual(f.logabsdet,np.log(2))
        x = torch.randn(4,dtype=torch.double)
        self.close(inverse(f)(x),f(x))

    def test_snapshot_import_and_isolation(self):
        medium = TreeProjection(64,64,8,{2:1,8:2}).double()
        op = OrderedTree(medium,self.order.numpy())
        x = self.x
        a = snapshot(op)
        before = op(x)
        with torch.no_grad():
            medium.blocks.zero_()
        self.close(a(x),before)
        with self.assertRaises(ValueError):
            snapshot(OrderedTree(medium,self.order.numpy(),self.order.roll(1).numpy()))
        with self.assertRaises(ValueError):
            snapshot(TreeProjection(64,64,8,{},bias=True))
        with self.assertRaises(ValueError):
            snapshot(self.a,dtype=torch.float32)(x)
        with self.assertRaises(ValueError):
            Tree(a.leaves,a.edges,self.order*0)

    def test_discovery_to_solution(self):
        src,m = planted(45,{2:1,4:1,8:1},self.order)
        # Use one triangle to keep symmetric sibling rank one.
        # Symmetrize in tree coordinates, then undo the permutation.
        tree_order = m[self.order][:,self.order]
        perm = self.order.argsort()
        dense = (torch.tril(tree_order)+torch.tril(tree_order,-1).T)[perm][:,perm]
        fitted,_ = fit_products(lambda x:x@dense.T,64,symmetric=True,tie=True,dtype=torch.double)
        self.close(factorize(fitted)(self.x)@dense.T,self.x)
        self.close(snapshot(fitted)(self.x),fitted(self.x))
        # Peeling requires the true coordinate order. A bad order should fail
        # when a held-out threshold is enabled.
        with self.assertRaises(ValueError):
            peel(src,64,adjoint=src.T,max_rank=5,max_error=1e-6)
        known = Tree(src.leaves,src.edges,torch.arange(64))
        peeled = peel(known,64,adjoint=known.T,max_rank=5,max_error=1e-8)
        self.close(factorize(peeled)(self.x)@tree_order.T,self.x)
        other = fit_ranked(lambda i,j:m.numpy()[i,j],64,max_rank=2,dtype=torch.double)
        self.close(snapshot(other.compact())(self.x),other(self.x))
        self.close(factorize(other.compact())(self.x)@m.T,self.x)

    def test_differentiable_rhs(self):
        f = factorize(self.a)
        x = self.x.clone().requires_grad_()
        f(x).sum().backward()
        self.close(x.grad,torch.ones_like(x)@self.A.inverse())


if __name__=="__main__":
    unittest.main()
