\\ Replay the search on the two successful conics. See points.gp for the proof.
default(recover,0);
f=y^3-3*y+1; K=nfinit(f); t=Mod(y,f);
P=concat(apply(p->idealprimedec(K,p),[13,17,19,101]));
coord(z)=vector(3,i,polcoef(lift(z),i-1));
valK(v)=sum(i=1,3,t^(i-1)*v[i]);
mm(z)=matrix(3,3,i,j,coord(z*t^(j-1))[i]);
kernelmod(M,q)={
 my(n=matsize(M)[2],H=lift(matker(Mod(M,q))));
 mathnf(concat(H,q*matid(n)))
};
roots(P,h)={
  my(R=nfmodprinit(K,P),v=polrootsmod(sum(i=0,poldegree(h),nfmodpr(K,polcoef(h,i),R)*x^i)));
  apply(z->Mod(nfmodprlift(K,z,R),f),v)
};
loc(P)=if(P.f==3,matid(3),Mat([1,(-P[2][1])%P.p,(-P[2][1])^2%P.p]));
visit(X,e)={
 my(a,b,c,A,B,C,D,L,Q,Z,Y,U,W,limit=4);
 [A,B,C,D]=X;
 [a,b,c]=e;
 L=2*A*x^2-C; Q=4*A*a*x-2*C*b;
 U=a*L-x*Q;W=b*L-Q;Y=A*U^2-C*W^2;
 my(M=List([matid(6)]),T=matrix(3,3,l,k,nfeltembed(K,t^(k-1))[l]));
 for(l=1,#P,if(idealval(K,B,P[l]),
   my(p=P[l],rr=roots(p,Y),N=List());
   for(r=1,#rr,
      my(m=loc(p)*concat(matid(3),-mm(rr[r])));
      for(n=1,#M,my(H=M[n]);listput(N,H*kernelmod(m*H,p.p)))
   );M=N
 ));
 if(!#M,error("no slopes"));
 my(G=matconcat([T,matrix(3,3);matrix(3,3),T]));
 for(k=1,#M,
   my(H=M[k],V=H*qflll(G*H,0),F=(G*V)~*(G*V));
   Z=V*qfminim(F,limit*matdet(F)^(1/6),100000,2)[3];

   for(h=1,#Z,
     my(r=valK(Z[1..3,h]),s=valK(Z[4..6,h]),l=2*A*r^2-C*s^2,m=4*A*a*r-2*C*b*s,u=a*l-r*m,w=b*l-s*m,xx=A*u^2,yy=xx-C*w^2);
     if(!xx || !yy || xx==yy || xx==-yy,next());
     if(issquare(norm(yy/B)) && #nfroots(K,x^2-yy/B),print("recovered ",lift([xx,yy]));return())
   )
 );
 error("missed witness")
};
visit([2-t^2,24947*(t^2+1),2-t^2,4*t^2+t+1],[2-t^2-t,t^2+1,t^2-2]);
visit([-2*t-1,5252*t^2+1313*t+1313,-5*t-3,3-t],[7-2*t^2-4*t,t-5,t+1]);
quit
