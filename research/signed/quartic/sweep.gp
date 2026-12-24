\\ 14.3 extended comparison. PARI/GP 2.19.1. Pollack plus first.
require(ok,msg)=if(!ok,error(msg));
base=ellinit([-1,0]); [M,phi]=msfromell(base,1);
require(mseval(M,phi,[oo,0])==1/4,"base period");
twists=[34,41,65,137,145,154,161,194,226,257,265,299,313,323,353,371,386,395,410,434,442,457,505,514,602,658,674,689,721,731,761,793,866,889,890,905,985,995];
res(z)={
  require(valuation(z,3)>=0 && padicprec(z,3)>=6,"precision or integrality");
  lift(z)%729
};
pair(z)=apply(res,z);
det2(a,b)=a[1]*b[2]-a[2]*b[1];
\\ Normalized log products through T^2. Both signed series start at degree two.
logs(k,n)=prod(j=1,n,if(j%2==k,(1+sum(t=1,2,sum(l=0,2,binomial(t*3^(j-1),l)*x^l)))/3+O(x^3),1));
jet(s,L)={
  require(serprec(s,variable(s))>4,"short series");
  for(j=0,1,require(valuation(polcoef(s,j),3)>=9,"lower coefficients"));
  3*sum(j=0,2,polcoef(s,j+2)*x^j)/L
};
compare(d,P,n,mp,lp,lm,{checkscalar=1})={
  my(E=ellinit([-d^2,0]),red=ellglobalred(E),D=quaddisc(d),e=kronecker(D,3));
  my(g=log(4+O(3^n)),h=-log(red[1]+O(3^n))/g,H=[h+3/4,h+1/4]);
  my(R,S,F,A,B,C,J,k);
  require(red[1]==if(d%2,32,16)*d^2,"conductor");
  require(ellap(E,3)==0 && ellrootno(E)==1 && red[2]==[1,0,0,0],"model");
  R=([2,6;2,-2]*ellpadicregulator(E,3,n,P)~/g^2)~;
  S=mspadicseries(mspadicmoments(mp,phi,D));
  F=[jet(S[1],lp),-e*jet(S[2],lm)]/if(D==d,1,2);
  A=apply(s->polcoef(s,0),F);
  B=apply(s->polcoef(s,1),F);
  J=apply(s->polcoef(s,2),F);
  C=vector(2,i,J[i]-(H[i]-2)*(H[i]-4)*A[i]/8);
  require(valuation(vector(2,i,2*B[i]-(H[i]-2)*A[i]),3)>=6,"cubic");
  require(valuation(det2(A,R),3)>=6,"leading line");
  k=2*red[3]/elltors(E)[1]^2;
  require(valuation(k,3)==0 && (!checkscalar || valuation(A-k*R,3)>=6),"arithmetic comparison");
  [d,k,pair(H),pair(A),pair(R),pair(J),pair(C),res(det2(C,R)),res(det2(C,A)),res(det2(B,R))]
};
run()={
  my(n=16,m=19,mp=mspadicinit(M,3,n,1),mq=mspadicinit(M,3,m,1));
  my(E,r,P,d,a,b);
  for(i=1,#twists,
    d=twists[i]; E=ellinit([-d^2,0]); r=ellrank(E);
    require(r[1..2]==[2,2] && #r[4]==2,"rank");
    P=ellsaturation(E,r[4],7);
    require(ellisoncurve(E,P)==[1,1],"point input");
    a=compare(d,P,n,mp,logs(0,n),logs(1,n));
    b=compare(d,P,m,mq,logs(0,m),logs(1,m));
    require(a==b,"working precision");
    print(a," ",P)
  )
};
run();
