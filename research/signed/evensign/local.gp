\\ Local even-sign block over the first two cyclotomic layers.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
ks=select(k->k%3,[1..36]);
basis1(k)={
  my(i=7*k%8,j=2*k%3);
  1+a^i*(1+t)^j*3^((k-15*i-8*j)/24)
};
prepare(d0)={
  d=d0;
  poly=y^8-216*d^2*y^4-3888*d^4;
  cyclo=subst(x^3-3*x+1,x,(x-1)^3-3*(x-1));
  if(full,
    [F,a,w0,q]=polcompositum(subst(poly,y,x),cyclo,3);
    w=w0-1;
    C=nfinit(F);
    J=idealprimedec(C,3)[1];
    require(J.e==72,"ramification");
    bid=idealstar(C,idealpow(C,J,109),1,3);
    require(bid.cyc==vector(72,k,3),"local unit rank"),
    a=Mod(y,poly); w=Mod(x-1,cyclo)
  );
  t=w^3-3*w;
  require(t^3-3*t+1==0,"first layer");
  u=a^2/(6*d); xt=2*d*u/(u^2-3); yt=d*a/3;
  require(yt^2==xt^3-d^2*xt && 3*xt^4-6*d^2*xt^2-d^4==0,"torsion");
  h=(3*xt^2-d^2)/(2*yt)
};
tangent(z)=(1+d^2*z^4)*(1+h*z)+(yt-h*xt)*z^3;
\\ A monomial of exact depth k and the coordinate at depth k.
term(k)={my(i=5*k%8,j=8*k%9);a^i*(1+w)^j*3^((k-45*i-8*j)/72)};
digit(v,k)={
  my(i=5*k%8,j=8*k%9,e=(k-45*i-8*j)/72);
  Mod(polcoef(polcoef(liftall(v),j,x),i,y)*3^(-e),3)
};
init()={
  E=vector(108,k,if(k%3,1+term(k),(1+term(k/3))^3));
  L=vector(108,k,digit(E[k]-1,k));
  for(k=1,108,require(L[k]!=0,"filtration pivot"))
};
clog(v)={
  if(full,return(Mod(ideallog(C,v,bid),3)));
  my(out=vector(108),z);
  require(digit(v-1,0)==0,"principal unit");
  for(k=1,108,
    z=lift(-digit(v-1,k)/L[k]);
    if(z,v*=E[k]^z);
    if(k%3,out[k]=-z)
  );
  Mod(out~,3)
};
delta(V)=vector(#V-1,i,V[i+1]-V[i]);
verify(d0)={
  prepare(d0); if(!full,init());
  my(s=w,V=vector(9,i,my(r=clog(tangent((s+1)^2)));s=s^2-2;r));
  my(B=Mat(apply(k->clog(basis1(k)),ks)),z);
  require(s==w && matrank(Mat(V))==6 && matrank(B)==24,"ranks");
  my(v3=[0,0,0,0,0,0,0,2,0,0,0,0,1,0,1,2,0,0,0,0,1,0,2,if(d==91,2,1)]);
  my(v2=vector(24,i,if(i==13 || i==21 || i==24,2,0)));
  my(v1=vector(24,i,if(i==24,2,0)));
  for(i=1,3,V=delta(V));
  for(i=1,3,
    z=[v3,v2,v1][i];
    require(matrank(Mat(V))==4-i && B*z~==V[1],"even descent");
    print(d," length ",4-i," powers ",z);
    V=delta(V)
  );
  require(matrank(Mat(V))==0,"end")
};
print("depths ",ks);
verify(91);
verify(97);
quit
