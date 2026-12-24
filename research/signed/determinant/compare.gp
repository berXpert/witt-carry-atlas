\\ Chapter 14.3. PARI/GP 2.19.1, run with gp -fq -s 2048M.
\\ No call to ellpadicbsd. Rows are in Pollack plus,minus order.
require(ok,msg)=if(!ok,error(msg));
base=ellinit([-1,0]);
[M,phi]=msfromell(base,1);
require(mseval(M,phi,[oo,0])==1/4,"base normalization");
curves=[299,154,257,323,674,866,34,793];
points=[[[637,14196],[-19044/169,6459090/2197]],[[-98,1176],[350,5880]],[[-114383025/485809,535260279840/338608873],[34225/49,5887440/343]],[[7225/16,429165/64],[8993/16,697935/64]],[[-576,8400],[-1039682/1681,459109728/68921]],[[-578,15504],[16600322/5329,64969361856/389017]],[[-16,120],[-2,48]],[[-152100/841,253241430/24389],[-17424/25,1248324/125]]];
cut=[6,6,6,4,3,2,2];
res(z,k)={
  require(valuation(z,3)>=0 && padicprec(z,3)>=k,"precision or integrality");
  lift(z)%3^k
};
pair(z,k)=apply(v->res(v,k),z);
det2(a,b)=a[1]*b[2]-a[2]*b[1];
\\ Normalized logarithm factors through T^8. Use exact truncated polynomials.
logs(k,n)=prod(j=1,n,if(j%2==k, (1+sum(t=1,2,sum(l=0,8,binomial(t*3^(j-1),l)*x^l)))/3+O(x^9),1));
raw(s)={
  require(serprec(s,variable(s))>8,"short series");
  for(j=0,1,require(valuation(polcoef(s,j),3)>=10,"lower term"));
  sum(j=2,8,polcoef(s,j)*x^j)
};
\\ Extract coefficients of Y^(H/2) W^j in increasing order. H is integral at 3.
center(F,H)={
  my(u=res(H/2,12), c=vector(4), t=F);
  for(j=1,4,
    c[j]=polcoef(t,2*j);
    t-=c[j]*sum(i=0,8-2*j,binomial(u-j,i)*x^(2*j+i));
    if(j<4,require(valuation(polcoef(t,2*j+1),3)>=cut[2*j],"reflection"))
  );
  c
};
\\ Exact finite quotient using all paired modular symbols. Correct its linear term.
layer(d,n)={
  my(D=quaddisc(d),U=select(u->gcd(u,D)==1,[1..D]),chi=apply(u->kronecker(D,u),U));
  my(b=3^(n+1),g=Mod(4,b),J=vector(3^n,j,lift(g^(j-1))/b));
  my(V=vector(3^n,j,sum(i=1,#U,chi[i]*mseval(M,phi,[oo,J[j]+U[i]/D]))*if(D==d,2,1)));
  my(B=prod(i=1,n-1,if((n-i)%2,polcyclo(3^i,x),1)),W=Polrev(V),P,L,z);
  require(W%B==0 && subst(W,x,1)==0,"finite projection");
  P=(-1)^(n\2+1)*subst(W\B,x,1+x);
  L=subst(prod(i=1,n,if((n-i)%2,1,polcyclo(3^i,x))),x,1+x);
  z=polcoef(P,1)/polcoef(L,0);
  require(valuation(z,3)>=0 && valuation(content(P),3)>=0,"layer integrality");
  P-z*x*L
};
test(d,P,n,mp,lp,lm,exact)={
  my(E=ellinit([-d^2,0]),red=ellglobalred(E),D=quaddisc(d),v=kronecker(D,3));
  my(g=log(4+O(3^n)),h=-log(red[1]+O(3^n))/g,H=[h+3/4,h+1/4]);
  my(r=ellrank(E),R,S,F,C,J,A,delta,deltaC,deltaA,k,mom,ref);
  require(r[1]==2 && r[2]==2 && ellrootno(E)==1 && ellap(E,3)==0,"rank and prime");
  require(red[2]==[1,0,0,0] && ellisoncurve(E,P)==[1,1],"model or points");
  R=([2,6;2,-2]*ellpadicregulator(E,3,n,P)~/g^2)~;
  require(valuation(R-([2,6;2,-2]*ellpadicregulator(E,3,n,ellsaturation(E,P,7))~/g^2)~,3)>=8,"saturation");
  S=mspadicseries(mspadicmoments(mp,phi,D));
  F=[3*raw(S[1])/lp,-3*v*raw(S[2])/lm]/if(D==d,1,2);
  if(exact,
    \\ T^2 D_n controls the corrected error. Odd levels lose one
    \\ trit at degree four, even levels first lose one at degree eight.
    for(i=1,2,
      ref=layer(d,4+i);
      for(j=2,8,
        require(valuation(polcoef(F[i],j)-polcoef(ref,j),3)>=if((i==1 && j>=4) || j==8,2,3),"exact layer mismatch")
      )
    )
  );
  C=vector(2,i,center(F[i],H[i]));
  J=vector(7,j,vector(2,i,polcoef(F[i],j+1)));
  A=J[1];
  k=2*red[3]/elltors(E)[1]^2;
  require(valuation(A-k*R,3)>=8,"arithmetic comparison");
  delta=apply(a->det2(a,R),J);
  require(valuation(delta[2]-A[1]*R[2]/4,3)>=8,"forced cubic");
  deltaC=vector(4,j,det2([C[1][j],C[2][j]],R));
  deltaA=vector(4,j,det2([C[1][j],C[2][j]],A));
  mom=vector(7,j,pair(J[j],cut[j]));
  [d,k,pair(H,6),pair(R,6),mom,vector(7,j,res(delta[j],cut[j])),vector(4,j,pair([C[1][j],C[2][j]],cut[2*j-1])),vector(4,j,res(deltaC[j],cut[2*j-1])),vector(4,j,res(deltaA[j],cut[2*j-1]))]
};
run(n,exact)={
  my(mp=mspadicinit(M,3,n,1),lp=logs(0,n),lm=logs(1,n));
  vector(#curves,j,test(curves[j],points[j],n,mp,lp,lm,exact))
};
\\ Integer calculation for the three focal analytic determinants.
\\ No regulator, overconvergent moments, or p-adic logarithm enters this test.
profile(d,N)={
  my(n=if(d==257,7,5),powers=[layer(d,n),layer(d,6)],Y=Mod(4,3^7));
  my(h=select(j->lift((N*Y^j)^2)==1,[0..728]),H,c,q,moduli);
  require(#h==1,"Fricke shift");
  H=[h[1]+3/4,h[1]+1/4];
  c=matrix(4,2);
  for(i=1,2,
    for(j=1,4,
      c[j,i]=polcoef(powers[i],2*j)-sum(t=1,j-1,c[t,i]*binomial(H[i]/2-t,2*(j-t)))
    )
  );
  moduli=[if(d==257,27,9),9,3];
  q=vector(3,j,lift(Mod(det2(c[j+1,],c[1,]),moduli[j])));
  print("exact ",d," levels ",n,",6   Q2,Q3,Q4 mod ",moduli," = ",q);
  q
};
main()={
  my(rows=run(16,1));
  require(rows==run(19,0),"working precision mismatch");
  print("T^2..T^8 trits ",cut,". W^1..W^4 use even T cutoffs.");
  print("d, k, H, R, raw, raw det R, centered, centered det R, centered det A");
  for(j=1,#rows,print(rows[j]));
  for(j=1,3,
    my(q=profile(curves[j],ellglobalred(ellinit([-curves[j]^2,0]))[1]),z=rows[j][9]);
    require(q==[z[2]%if(j==3,27,9),z[3]%9,z[4]%3],"exact determinant")
  );
  print("All eight curves passed exact level 5/6 and working precision 16/19 checks.")
};
main();
