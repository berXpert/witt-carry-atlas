default(recover,0);
need(ok,msg)=if(!ok,error(msg));
curve(c,n)=ellinit([0,-45*core(n)*c,0,4*core(n)^2*c*(81*c+n),0]);

localok(E,d,p,k)={
 my(z=p^k,b=E.a4/d,A=E.a2);
 for(u=0,z-1,if(issquare(Mod(d*u^4+A*u^2+b,z)),return(1)));
 forstep(v=0,z-1,p,if(issquare(Mod(d+A*v^2+b*v^4,z)),return(1)));
 0
};
desc(E)={
 my(B=Vec(factor(abs(E.a4))[,1]),V=List());
 for(i=0,2^(#B+1)-1,
  my(d=prod(j=1,#B,if(bittest(i,j-1),B[j],1))*if(bittest(i,#B),-1,1));
  if(d<0 && E.a4>0,next);
  if(localok(E,d,2,10) && localok(E,d,5,4),listput(V,d))
 );
 Set(Vec(V))
};
test(c,n,l,M)={
  my(E=curve(c,n),G=ellglobalred(E),P,Q,U=List(),P0=List());
  my(T=729*c/n-16,h=3^(valuation(l^2-1,3)-1),d=core(n),t=sqrtint(d*n));
  P=[4*d*n/81,4*t^3*(T+18)/729];
  Q=[9*d*c,6*d*c*t];
  need(ellisoncurve(E,[P,Q])==[1,1],"sections");
  need(ellap(E,3)==0 && E.disc%3 && ellrootno(E)==1,"good and signs");
  need(M==G[1] && G[2][1]==2 && E.disc>0 && E.a4<0,"period model");
  need(!issquare(E.a4) && !issquare(E.a2^2-4*E.a4),"no 4-isogeny");
  need(729*c-16*n==4*l^3 && 81*c+n<0,"parameters");
  my(F=ellinit([0,-2*E.a2,0,E.a2^2-4*E.a4,0]),r=-(81*c+n));
  need(desc(E)==Set([1,-r,d,-d*r]) && desc(F)==Set([1,l,-d,-d*l]),"rank upper bound");
  for(i=1,matsize(G[4])[1],
    my(p=G[4][i,1],a=elllocalred(E,p));
    if(a[4]%3==0,listput(P0,p));
  );
  need(Vec(P0)==[l] && ellap(E,l)==1 && elllocalred(E,l)[2]==7,"full marked set");
  forprime(p=5,300,
    if(M%p && denominator(P[1])%p && denominator(Q[1])%p,
      my(F=ellinit(E,p),m=ellcard(F));
      if(valuation(m,3)==1,
        my(A=ellmul(F,P,m/3),B=ellmul(F,Q,m/3));
        if(A!=[0] || B!=[0],
          my(j=if(A==[0],3,if(B==[0],0,if(A==B,1,2))));
          if(j!=3,need(ellmul(F,A,j)==B,"projection"));
          if(!#U || U[1][2]!=j,listput(U,[p,j]));
          if(#U==2,break)
        )
      )
    )
  );
  need(#U==2,"independence");
  my(L=[3,5,7,11,13,17,19,37,43,67,163]);
  my(V=vector(#L,i,my(r=L[i],u=0);
    forprime(p=3,200,
      if(M%p && p!=r && polisirreducible(Mod(1,r)*(x^2-ellap(E,p)*x+p)),u=p;break)
    );
    need(u>0,"odd isogeny");
    [r,u,ellap(E,u)]
  ));
  print([c,n,l,M,E.a2,E.a4,Vec(U),V])
};
test(4,-367,13,602329208);
test(100,-8107,37,232530200);

sums(c,n,M,low)={
  my(E=curve(c,n),B=ceil(4*sqrt(M)),P=2^80,W=floor(P*exp(-2*Pi/sqrt(M))));
  my(A=ellan(E,3^(low+2)*B));
  for(j=low,low+1,
    my(q=3^(j+1),R=vector(q));
    forstep(k=q*B,1,-1,
      my(i=(k-1)%q+1);R[i]=(W*R[i])\P+(P*A[k])\k
    );
    print([M,j,B,W,R])
  )
};
if(full,sums(4,-367,602329208,2);sums(100,-8107,232530200,3));
quit
