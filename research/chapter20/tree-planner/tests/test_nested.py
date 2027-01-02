from unittest import TestCase
import torch
from wittalgebra import Tree
from wittplan import Uniform, reduce_family, compile_chain, profile_chain

D = torch.float64


def family(seed,order,channels=1):
    rng = torch.Generator().manual_seed(seed)
    b = 4
    g = len(order)//b
    I = torch.eye(b,dtype=D)
    z = torch.randn(g,b,b,dtype=D,generator=rng)
    q = I-1./b
    # Both row sums and column sums agree, with nonsymmetric detail.
    leaves = 1.2*I+.1*(q@z@q)
    rates = tuple(torch.full((2**j,),.01*(j+1),dtype=D)
                  for j in range(g.bit_length()-1))
    if channels==1:
        return Uniform(order,leaves,rates)
    # Two local fields. Only the first passes between nodes.
    leaves = torch.kron(leaves,torch.diag(torch.tensor([1.,0.],dtype=D)))
    leaves += torch.kron(I,torch.tensor([[0.,0.],[.2,.9]],dtype=D))
    first = torch.tensor([1.,0.],dtype=D)
    edges = {}
    for c in rates:
        h = 2*len(c)
        w = torch.tile(first,(h,len(order)//h)).unsqueeze(-1)
        edges[h] = w*.01*len(c).bit_length(),w
    return Tree(leaves,edges,torch.arange(2*len(order)))


class NestedTests(TestCase):
    def setUp(self):
        torch.manual_seed(42)
        self.p = torch.randperm(64)
        self.a = family(23,self.p)
        self.b = family(34,self.p.flip(0))
        self.x = torch.randn(2,64,3,dtype=D).transpose(1,2)
        self.eye = torch.eye(64,dtype=D)

    def test_order_and_algebra(self):
        fit = reduce_family([self.a,self.b])
        self.assertEqual(fit.level_ranks,(1,)*4)
        a,b = fit.operators
        self.assertEqual(fit.nbytes,a.nbytes+b.coefficient_bytes)
        x = self.x
        torch.testing.assert_close(a.basis.decode(a.basis.encode(x)),x.reshape(-1,64))
        A,B = (op(self.eye).T for op in (self.a,self.b))
        self.assertGreater((A@B-B@A).norm().item(),.01)
        for op,ref in ((a,A),(b,B),(a@b,A@B),(a+b,A+B),(a-b,A-B),(a.T,A.T),
                       (a.shifted(2),A+2*self.eye),(a.power(0),self.eye),
                       (b.inverse(),torch.linalg.inv(B)),(a.power(-2),torch.linalg.matrix_power(A,-2))):
            self.assertEqual(op.nbytes,a.nbytes)
            torch.testing.assert_close(op(x),x@ref.T,atol=2e-12,rtol=1e-10)
        result = compile_chain([self.a,self.b,self.a],repeat=3)
        torch.testing.assert_close(result(x),x@torch.linalg.matrix_power(A@B@A,3).T)
        self.assertEqual(result.nbytes,a.nbytes)

    def test_closure_includes_both_directions(self):
        data = family(10,self.p,2)
        for op in (data,data.T):
            a = reduce_family([op],max_rank=2)
            self.assertEqual(a.level_ranks,(2,)*4)
            x = torch.randn(4,128,dtype=D)
            torch.testing.assert_close(a.operators[0](x),op(x))
            with self.assertRaisesRegex(ValueError,"lost"):
                reduce_family([op],max_rank=2,closure=False)

    def test_dropped_energy_and_saturation(self):
        g = 16
        def make():
            def rand(h):
                return torch.randn(h,64//h,3,dtype=D)
            return Tree(torch.randn(g,4,4,dtype=D),
                        {h:(rand(h),rand(h)) for h in (2,4,16)},self.p)
        pair = [make(),make()]
        for k in (1,3,5,8,32):
            f = reduce_family(pair,max_rank=k,max_error=None)
            self.assertEqual(bool(f.saturated),k<32)
            for a,r,loss in zip(pair,f.operators,f.relative_errors):
                y = a(self.eye)
                self.assertAlmostEqual(float((r(self.eye)-y).norm()/y.norm()),loss,places=12)
        self.assertLess(max(f.relative_errors),1e-12)
        torch.testing.assert_close(f.operators[0].power(0)(self.x),self.x)

    def test_reload(self):
        import io
        from wittplan import Reduced
        source = compile_chain([self.a,self.b],repeat=4)
        f = io.BytesIO()
        torch.save(source.state_dict(),f)
        f.seek(0)
        state = torch.load(f,weights_only=True)
        restored = Reduced.from_state_dict(state)
        torch.testing.assert_close(source(self.x),restored(self.x),atol=0,rtol=0)
        for key,value in (("format",2),("order",torch.zeros_like(self.p)),("ranks",(3,)*4),
                          ("blocks",state["blocks"][:-1]),("transforms",state["transforms"][::-1])):
            with self.assertRaises(ValueError):
                Reduced.from_state_dict(dict(state,**{key:value}))

    def test_rejections(self):
        a,b = [compile_chain([src]) for src in (self.a,self.b)]
        with self.assertRaises(ValueError):
            a@b
        with self.assertRaises(ValueError):
            (a-a).inverse()
        for source in ([],[self.a,family(9,self.p.roll(1))]):
            with self.assertRaises(ValueError):
                compile_chain(source)
        for kw in (dict(repeat=0),dict(max_rank=0),dict(rtol=1),dict(max_error=float("nan"))):
            with self.assertRaises(ValueError):
                compile_chain([self.a],**kw)
        for x in (self.x.float(),self.x[:,:,:10]):
            with self.assertRaises(ValueError):
                a(x)

    def test_sequence_planner(self):
        x = self.x.reshape(6,64)
        cat = profile_chain([self.a,self.a],x,repeat=2,ranks=(1,),repeats=2,periodic=True)
        rows = {r.name:r for r in cat.records}
        self.assertEqual(rows["sequential"].nbytes,self.a.nbytes)
        self.assertLess(rows["shared-1"].error,1e-10)
        self.assertGreater(rows["cyclic-fft"].error,.01)
        plan = cat.choose(calls=1000,rtol=1e-10)
        torch.testing.assert_close(plan(x),self.a(self.a(self.a(self.a(x)))))

    def test_periodic_hypothesis(self):
        class Cyclic:
            nbytes = 1024
            def __call__(self,x):
                return .6*x+.4*x.roll(1,-1)
        op = Cyclic()
        cat = profile_chain([op],torch.randn(4,73),repeat=3,ranks=(),repeats=2,periodic=True)
        plan = cat.choose(calls=10,max_bytes=400)
        self.assertEqual(plan.name,"cyclic-fft")
        x = torch.randn(3,73)
        torch.testing.assert_close(plan(x),op(op(op(x))))
