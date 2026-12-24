default(recover,0);
need(ok,msg)=if(!ok,error(msg));
roots(f,z)={
  my(F=factor(f),r=List());
  for(i=1,matsize(F)[1],my(g=F[i,1]);if(poldegree(g,z)==1,listput(r,-polcoef(g,0,z)/polcoef(g,1,z))));
  Set(Vec(r))
};
covers()={
  my(F=ellinit([0,-20*a,0,64*a*(a+9),0]),E=ellinit([0,10*a,0,9*a*(a-16),0]));
  my(P=[16,32*(a+2)],Q=[4*a,48*a],C=elladd(F,P,Q),D=elladd(F,C,Q));
  need(ellisoncurve(F,[P,Q])==[1,1] && D[1]==144,"sections");
  need([(Q[2]/2/Q[1])^2,(C[2]/2/C[1])^2]==[36,9],"dual");
  for(i=1,4,
    my(h=ellxn(if(i<=2,F,E),3),g=h[1]-[16,144,36,9][i]*h[2]);
    need(poldegree(g,x)==9 && polcoef(g,9,x)==1 && polisirreducible(subst(g,a,2)),"degree nine"));
  my(B=64*a*(a+9),A=-20*a,h=ellxn(F,3),g=x^4-6*B*x^2-4*A*B*x-3*B^2,k=3*x^4+4*A*x^3+6*B*x^2-B^2);
  need(h==[x*g^2,k^2],"triplication");
  my(num=3*x*y^2-4*y^2+6*x^2*y+24*x*y-x^3+12*x^2);
  need(subst(num,y,-4)==-(x+4)^3 && !issquare(97),"exceptional denominator");
  need(x*(x^8-6*y*x^7-4*A*y*x^5-3*y^2*x^6)-4*(3*x^8+4*A*x^6+6*y*x^7-y^2*x^6)==x^6*(80*a*(y+4)-num),"elimination");
  print("Four degree-nine polynomials irreducible at a=2");
  num
};
pencil(num)={
  my(r=num/(80*(y+4)),p=100*(y+4)^2*(64*r*(r+9)-y*x^3));
  my(U=-(y^2+6*y+8)*x+2*y^2+24*y+64,V=x^3-(6*y+12)*x^2-(12*y^2+78*y+72)*x+22*y^2+56*y-64);
  my(G=y^4+136*y^3+864*y^2+1856*y+896);
  need(polisirreducible(G) && abs(polresultant(p,U,x)/((y+4)^8*G^2))==4,"pencil base");
  my(H=polresultant(p,V-t*U,x)/((y+4)^6*G^2));
  H=H/content(H);
  my(f=97*t^4-6632*t^3+171222*t^2-1905272*t+7636777);
  need(poldegree(H,y)==2 && poldisc(H,y)==4000^2*(t+1)^2*f && poldisc(f,t)!=0,"quartic");
  need(subst(H,t,-1)==-18000000*y^2,"singular parameter");
  for(i=1,3,need(subst(f,t,[9,14,29][i])==[400,225,1800][i]^2,"quartic points"));
  need(subst(f,t,x+9)==97*x^4-3140*x^3+39300*x^2-152000*x+160000,"translated");
  my(ans=List());
  for(i=1,4,my(k=[-1,9,14,29][i],Y=roots(subst(H,t,k),y));
    for(j=1,#Y,my(w=Y[j],X=roots(gcd(subst(p,y,w),subst(V-k*U,y,w)),x));
      for(l=1,#X,if(X[l]*w,listput(ans,[k,X[l],w,subst(subst(r,y,w),x,X[l])])))));
  need(Vec(ans)==[[9,-4,14,-2],[14,-12,-36,27],[14,12,60,36],[29,-12,-6,9]],"candidate list");
  print("Nonzero candidates [t,z,v,a] ",Vec(ans))
};
allowed(A,B,L,m)={
  my(s=vector(m,i,0),out=List());
  for(i=0,m-1,s[1+i^2%m]=1);
  for(i=1,#L,my(d=L[i]);
    for(j=0,m-1,
      if(s[1+(d*j^4+A*j^2+B/d)%m] || s[1+(d+A*j^2+B/d*j^4)%m],listput(out,d);break)));
  Set(Vec(out))
};
descent()={
  my(l=-190,C=39300,A=97,B=-3140,R=800);
  my(X=x,W=y,h=t);
  need((X^2-A)*((X^2-A)*h^2-(2*l*X+B)*h+l^2-R*X-C)==((X^2-A)*h-l*X-B/2)^2-(R*X^3+C*X^2+(l*B-R*A)*X+B^2/4+A*(l^2-C)),"square");
  my(J=ellinit([0,C,0,R*(l*B-R*A),R^2*(B^2/4+A*(l^2-C))]));
  my(K=ellchangecurve(J,[30,-24800,0,0]));
  need(K[1..5]==[0,-39,0,384,0] && (-39)^2-4*384==-15,"descent pair");
  my(U=allowed(-39,384,[1,2,3,6],125),V=allowed(78,-15,[-15,-5,-3,-1,1,3,5,15],256));
  need(U==[1,6] && V==[-15,1],"local upper bounds");
  need(K.disc%7 && K.disc%11 && ellcard(K,7)==6 && ellcard(K,11)==18,"torsion bound");
  print("Square classes on J and dual ",U," ",V,". Good reduction orders 6 and 18.")
};
pencil(covers());
descent();
quit
