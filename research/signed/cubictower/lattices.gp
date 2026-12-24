\\ Short search for a nonrational point on E299, restricted to one descent branch.
default(recover,0);
f=y^3-3*y+1; K=nfinit(f); t=Mod(y,f); e=-t;
a=t^2+t-4; b=a+1; c=2*a-3*b; h=4*b-3*a;
da=3*t; db=3*t^2+2*t-9;
require(ok,msg)=if(!ok,error(msg));
require(a^2-2*b^2==e && h^2-2*c^2==e && da^2-e*db^2==23,"norm identities");
forms(u,v)={
  my(r,s,R,m,l);
  R=da*(u^2+e*v^2)+2*e*db*u*v;
  s=db*(u^2+e*v^2)+2*da*u*v;
  r=(R-h*s)/c;
  m=c*(r^2+2*s^2)+2*h*r*s;
  l=b*(r^2+2*s^2)+2*a*r*s;
  require(c*m==23*(u^2-e*v^2)^2,"descent norm");
  [r,s,m,l]
};
valK(V)=V[1]+V[2]*t+V[3]*t^2;
search()={
  my(P=nfmodprinit(K,idealprimedec(K,13)[1]),L=forms(x,1)[4],roots,n=0,found=0);
  roots=polrootsmod(sum(i=0,4,nfmodpr(K,polcoef(L,i),P)*x^i));
  require(#roots==2,"slopes");
  for(i=1,#roots,
    my(rho=Mod(nfmodprlift(K,roots[i],P),f));
    my(M=matrix(3,3,j,k,polcoef(lift(rho*t^(k-1)),j-1)%13));
    my(H=matconcat([13*matid(3),M;matrix(3,3),matid(3)]));
    H=H*qflll(H);
    my(Z=H*qfminim(H~*H,150)[3]);
    n+=#Z;
    for(j=1,#Z,
      my(u=valK(Z[1..3,j]),v=valK(Z[4..6,j]),r,s,m,l,X,Y);
      [r,s,m,l]=forms(u,v);
      if(!l || !m || !issquare(norm(13*e*c*l)),next());
      X=299*(l+m)^2/(4*l*m);
      if(poldegree(lift(X))<1,next());
      Y=nfroots(K,x^2-X^3+299^2*X);
      if(#Y,
        require(Y[1]^2==X^3-299^2*X,"point");
        found++;
        if(X==target,seen=1)
      )
    )
  );
  print("short vectors modulo sign, hits ",[n,found])
};
seen=0;
[r,s,m,l]=forms(7-3*t^2,7*t^2-3*t);
target=299*(l+m)^2/(4*l*m);
print("r, s, m, l ",apply(lift,[r,s,m,l]));
search();
require(seen,"target missed");
quit
