read("research/chapter14/rank4/models.gp");
section(s)={
 my(a=4*s^2,b=(1-3*s^2)^2,t=a/b,u=2*s/(1-3*s^2),z=(1+3*s^2)/(1-3*s^2));
 my(D=1-18*t^2-27*t^4,c=3*t+9*t^3);
 my(P=[b^2*c,b^3*D*u],Q=[b^2*(c+D/z^2),2*b^3*D*u/z^3]);
 my(h=ellinit([-(b^4+18*a^2*b^2-27*a^4),4*a*b*(b^4+27*a^4)]));
 need(ellisoncurve(h,[P,Q])==[1,1] && issquarefree(A(s)*B(s)),"small model");
 [h,P,Q]
};
dy(x0)={
 my(v=valuation(x0,2));
 need(x0!=0 && padicprec(x0,2)>=v+3,"precision");
 [v%2,lift(x0/2^v)%8]
};
localtest(k,C)={
 my(h=C[1],P=C[2],Q=C[3],f=x^3+h.a4*x+h.a6);
 my(R=polrootspadic(f,2,96));R=vecsort(Vec(R),(a,b)->(lift(a)%4)-(lift(b)%4));
 need(apply(t->lift(t)%4,R)==[0,1,3],"order");
 need(subst(deriv(f),x,P[1])<0 && Q[1]>0 && subst(deriv(f),x,Q[1])>0,"real point classes");
 need(apply(t->dy(P[1]-t),R)==[[0,7],[0,7],[0,1]] && apply(t->dy(Q[1]-t),R)==[[0,1],[1,1],[1,1]],"dyadic classes");
 print(k," ",apply(t->dy(P[1]-t),R)," ",apply(t->dy(Q[1]-t),R));
};
variations(v)={
 my(w=select(t->t!=0,v));
 sum(k=2,#w,w[k]*w[k-1]<0)
};
splitunit(K,u)={
 my(f=K.pol,g=lift(nfbasistoalg(K,u)),a=f,b=deriv(f)*g%f,r);
 my(v=[subst(a,x,0)],w=[pollead(a)]);
 while(b!=0,
   v=concat(v,subst(b,x,0));w=concat(w,pollead(b));
   r=-(a%b);a=b;b=r
 );
 need(poldegree(a)==0,"coprime");
 variations(v)==variations(w)
};
signcase(s)={
 my(h=section(s)[1],f=x^3+h.a4*x+h.a6);
 need(polisirreducible(f) && polsturm(f,[0,+oo])==2,"real places");
 my(K=bnfinit(f,1),U=K.fu);
 for(j=1,2,need(denominator(nfalgtobasis(K,U[j]))==1 && abs(norm(U[j]))==1,"unit"));
 my(z=apply(u->splitunit(K,u),U));
 if(s==2,
   need(bnfcertify(K) && K.cyc==[4] && vecmax(z)==0,"ordinary group and units");
   my(J=idealpow(K,K.gen[1],4),v=bnfisprincipal(K,J,3)[2]);
   need(idealhnf(K,v)==J && !splitunit(K,v),"connecting map");
   my(ray=bnrinit(K,[1,[0,1,1]]));
   need(ray.cyc==[4,2],"ray group");
   print("s=2 ordinary ",K.cyc," ray ",ray.cyc," units and square-ideal generator have equal upper signs"),
   need(vecmax(z)==1,"opposite-sign witness");
   print("s=6 integral unit of norm +/-1 with opposite upper signs")
 )
};
signcase(2);
signcase(6);
localtest(2,section(2));
localtest(6,section(6));
localtest(12334,left);
localtest(17306,right);
