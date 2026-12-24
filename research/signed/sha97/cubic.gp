\\ Signed specialization at the cubic character. Use 500000 terms per residue.
default(recover,0);
need(ok,msg)=if(!ok,error(msg));
B=500000; P=2^80;
E=ellinit([-363352,77839728]);
A=ellan(E,9*B);
need(ellap(E,2)==0,"base at two");
check(d)={
  my(H=ellinit([E.a4*d^2,E.a6*d^3]),g=ellglobalred(H),M=g[1]);
  need(g[2]==[1,0,0,0] && M==1535648*d^2,"minimal model and conductor");
  need(ellrootno(H)==1 && ellap(H,2)==0 && ellap(H,3)==0,"sign and traces");
  my(isog=[2,3,5,7,11,13,17,19,37,43,67,163]);
  my(witness=vector(#isog,i,my(l=isog[i],p=3,R=0);
    forprime(q=3,200,
      if(M%q && q!=l && polisirreducible(Mod(1,l)*(x^2-ellap(H,q)*x+q)),R=q;break)
    );
    need(R,"prime isogeny test");
    [l,R,ellap(H,R)]
  ));
  for(j=1,2,
    my(l=[37,1297][j],r=elllocalred(H,l));
    need(r[2]==7 && r[4]==3 && ellap(H,l)==1 && l%9==1,"split I3")
  );
  my(W=floor(P*exp(-2*Pi/sqrt(M))),D=4*d,V=vector(D,j,kronecker(d,j)),R=vector(9));
  forstep(k=9*B,1,-1,
    my(j=(k-1)%9+1);
    R[j]=(W*R[j])\P+(P*A[k]*V[(k-1)%D+1])\k
  );
  print([d,M,witness,W,R]);
};
check(91);
check(97);
quit
