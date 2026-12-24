\\ Independent finite examples for 14.9.8. No rank routine needed.
default(recover,0);
need(ok,msg)=if(!ok,error(msg));
checkedprimes(n)={
  my(F=factor(n));
  for(i=1,matsize(F)[1],need(isprime(F[i,1]),"prime proof"));
  F[,1]
};
classes(m,dual)={
  my(b=if(dual,64*(m+16)*(m+25),9*m*(m+16)));
  my(Q=checkedprimes((m+16)/729),R=checkedprimes((m+25)/18),M=checkedprimes(m));
  my(F=checkedprimes(b/3^8),I=if(dual,M,R),out=List());
  for(i=0,2^(#F+(1-dual))-1,
    my(d=prod(j=1,#F,if(bittest(i,j-1),F[j],1))*if(bittest(i,#F),-1,1));
    if(sum(j=1,#I,kronecker(d,I[j])!=1),next);
    if(sum(j=1,#Q,kronecker(if(d%Q[j],d,(d/Q[j])*(b/Q[j])),Q[j])!=1),next);
    listput(out,d)
  );
  Set(Vec(out))
};
witness(l,h,j,k,p)={
  my(m=l^(3*j)*h^(3*k)*p,q=(m+16)/729,r=(m+25)/18);
  need(isprime(l)&&isprime(h)&&isprime(p)&&#Set([l,h,p])==3&&min(l,min(h,p))>5,"marks");
  need(m%8==1 && type(q)=="t_INT" && type(r)=="t_INT" && q%3 && issquarefree(q*r),"factors");
  my(E=ellinit([0,10*(m+16),0,9*m*(m+16),0]),F=ellinit([0,-20*(m+16),0,64*(m+16)*(m+25),0]));
  need(F.a4==E.a2^2-4*E.a4 && F.disc==2^20*9*m*(m+16)^3*(m+25)^2,"models");
  need(ellisoncurve(E,[-m,4*m]) && ellisoncurve(F,[4*(m+16),48*(m+16)]),"points");
  need(elllocalred(F,3)[1]==0 && ellap(F,3)==0 && valuation(F.j,2)==2 && elllocalred(F,2)[4]%3,"small places");
  need(elllocalred(F,p)[2]==5,"auxiliary I1");
  my(U=checkedprimes(m),V=checkedprimes(q),W=checkedprimes(r));
  for(i=1,#U,my(t=U[i],a=elllocalred(F,t),b=elllocalred(E,t));
    need(a[2]==4+valuation(m,t)&&b[4]==2*a[4],"M");
    if(t!=p,need(ellap(F,t)==1,"split"))
  );
  for(i=1,#V,my(t=V[i],a=elllocalred(F,t),b=elllocalred(E,t));
    need(a[2]==3 && b[2]==3 && a[4]==b[4],"A")
  );
  for(i=1,#W,my(t=W[i],a=elllocalred(F,t),b=elllocalred(E,t));
    need(a[2]==6 && a[4]==2*b[4],"M prime")
  );
  my(e=classes(m,0),f=classes(m,1));
  need(e==Set([1,core(m*(m+16)),core(-m),core(-(m+16))])&&#e==4,"E descent");
  need(f==Set([1,core((m+16)*(m+25)),core(m+16),core(m+25)])&&#f==4,"F descent");
  my(s=3^(valuation(l^2-1,3)-1)+3^(valuation(h^2-1,3)-1));
  print([m,p,[l,3*j],[h,3*k],s,#e,#f])
};
print("T, p, two [prime, multiplicity] marks, H, descent image orders");
witness(13,37,1,1,147089);
witness(13,37,2,1,779357);
witness(13,37,1,2,81749);
witness(757,2917,1,1,316937);
quit
