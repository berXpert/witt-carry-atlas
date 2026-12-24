\\ Verify two independent orbits without any modular symbols or height data.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
f=y^3-3*y+1; K=nfinit(f); t=Mod(y,f);
sig(z)=subst(lift(z),y,t^2-2);
d=424099; E=ellinit([-d^2,0]);
V=[[-2223/4,79982799/8],[13375073/16,42152786577/64]];
require(ellrank(E,0,V)[2]==2,"rational rank upper bound");
point(g,e,r,s)={
  my(A,B,C,D,a,b,c,L,M,u,w,z,X,Y,xx,yy);
  [A,B,C,D]=g; [a,b,c]=e;
  require(2*A*a^2-C*b^2==D*c^2,"conic seed");
  L=2*A*r^2-C*s^2; M=4*A*a*r-2*C*b*s;
  u=a*L-r*M; w=b*L-s*M; z=c*L;
  X=A*u^2; Y=X-C*w^2;
  require(X+Y==D*z^2 && #nfroots(K,x^2-Y/B)==2,"square factors");
  xx=d*X/Y;
  yy=nfroots(K,x^2-xx^3+d^2*xx)[1];
  print("X, Y ",lift([X,Y]));
  [xx,yy]
};
p=point([2-t^2,24947*(t^2+1),2-t^2,4*t^2+t+1],[2-t^2-t,t^2+1,t^2-2],89*t^2+185*t-311,40*t^2-42*t-132);
q=point([-2*t-1,5252*t^2+1313*t+1313,-5*t-3,3-t],[7-2*t^2-4*t,t-5,t+1],104*t^2+118*t-291,26*t^2+17*t+50);
test()={
 my(Z=concat(V,[p,apply(sig,p),q,apply(sig,q)]),M=matrix(0,8));
 for(j=1,#Z,require(ellisoncurve(E,Z[j]),"point equation"));
 forprime(l=37,53,
   if(l%9!=1 && l%9!=8 || d%l==0,next());
   my(R=polrootsmod(f,l));
   for(j=1,3,
     my(a=R[j],Y=apply(z->subst(lift(z[1]),y,a)+Mod(0,l),Z));
     if(prod(i=1,6,Y[i]*(Y[i]-d)*(Y[i]+d))==0,next());
     for(h=0,1,
       my(v=concat(if(h,[d,2*d],[-1,d]),apply(z->z+h*d,Y)),w=apply(z->(1-kronecker(lift(z),l))/2,v),N=matconcat([M;Mat(w)]));
       if(matrank(Mod(N,2))>matsize(M)[1],M=N;print(l," ",lift(a)," ",h," ",w));
       if(matsize(M)[1]==8,print("rank lower bound 6");return())
     )
   )
 );error("rank")
};
test();
six()={
 my(pts=concat(V,[p,apply(sig,p),apply(sig,apply(sig,p)),q,apply(sig,q),apply(sig,apply(sig,q))]),M=matrix(0,8));
 forprime(l=5,431,
   if(l%9!=8 || l%4!=3 || d%l==0 || denominator(lift(pts),1)%l==0,next());
   my(H=ellinit(E,l),m=ellcard(H),R=polrootsmod(f,l));
   for(i=1,#R,
     my(T=apply(z->ellmul(H,subst(lift(z),y,R[i]),m/3),pts),Z=[0],row,N);
     for(j=1,#T,if(T[j]!=[0],Z=T[j];break));
     if(Z==[0],next());
     row=apply(z->if(z==[0],0,if(z==Z,1,2)),T);
     require(ellmul(H,Z,3)==[0] && apply(j->ellmul(H,Z,j),row)==T,"projection");
     N=matconcat([M;Mat(row)]);
     if(matrank(Mod(N,3))>matsize(M)[1],M=N;print([l,m,lift(R[i]),lift(Z),row]))
   );
   if(matsize(M)[1]==6,break)
 );
 require(matrank(Mod(M[,3..8],3))==6 && matrank(Mod(M[,1..2],3))==2,"Kummer ranks");print("cubic and rational Kummer ranks 6 and 2")
};
six();
quit
