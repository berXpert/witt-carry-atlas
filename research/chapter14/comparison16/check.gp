read("research/signed/retention/retention.gp");

need(poldisc(A(x))!=0 && abs(poldisc(A(x)))==2^44*3^21,"disc A");
need(abs(poldisc(B(x)))==2^44*3^35,"disc B");
need(abs(polresultant(A(x),B(x)))==2^54*3^24,"resultant");
need(B(x)==-243*x^8*A(1/(3*x)),"reciprocal");
marks16=[11,23,61];res16=[4,5,35];
W16=[13,47*29];
C16=matrix(3,3);D16=matrix(3,3);checked16=0;roots16=0;
data16=List();
{forprime(p=2,500,
  my(na=#polrootsmod(A(x),p),nb=#polrootsmod(B(x),p));
  if(p>3,need(na==nb && [0,2,8][1+(nb>0)+(nb>2)]==nb,"root types"));
  listput(data16,[p,na+nb]))}

history16(b,r,n)={
 my(P=concat(marks16,[b]),R=concat(res16,[r]),Z=vecprod(P),step=6*Z);
 my(m0=lift(chinese(concat([Mod(0,6)],vector(#P,i,Mod(n*R[i],P[i]))))));
 m0+=step*ceil((6*n-m0)/step);
 my(m=m0+step*x,U=n^8*A(m/n)/11,V=n^8*B(m/n)/(23*61*b));
 need(n^8%27==25 && gcd(6*Z,n)==1 && denominator([U,V])==1,"lift");
 my(prodloc=1);
 for(i=1,#data16,
   my(p=data16[i][1],rho=data16[i][2]);
   my(v=if(p<=3,0,if((Z*n)%p==0,1,rho)));
   my(v0=if(p==b,rho,v));
   need(#polrootsmod(U*V,p)==v,"local count");
   prodloc*=(p-v)/(p-v0);checked16++);
 need(prodloc==(b-1)/(b-2*#polrootsmod(B(x),b)),"ratio");
 [matrank(Mod(obmat(P,m0/n),3))==4,prodloc]
};
window16()={
 forprime(b=353,479,
   my(R=lift(polrootsmod(B(x),b)),h=0,m=#R,ratio);
   if(!m,next);
   for(i=1,m,
     my(v=history16(b,R[i],W16[1]));
     need(v==history16(b,R[i],W16[2]),"denominators");
     h+=v[1];ratio=v[2];roots16++);
   my(U=[h,h/m,h>0],V=[m,1,1],weights=[1,ratio,ratio/b]);
   C16+=U~*weights;D16+=V~*weights;
   print([b,m,h,ratio]));
 need(roots16==30 && checked16==5700,"window");
 my(out=matrix(3,3,i,j,C16[i,j]/D16[i,j]));
 need(out[,1]==[13/15,17/18,1]~,"previous control");
 print([roots16,checked16]);
 print(1.*out)
};
window16();
quit
