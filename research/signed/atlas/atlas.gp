\\ Exact modular symbols for positive squarefree twists at p=3.
\\ Standard output combines CSV with selection and completion comments.
[M,phi]=msfromell(ellinit([-1,0]),1);
require(ok,msg)=if(!ok,error(msg));
require(mseval(M,phi,[oo,0])==1/4,"base period");
D(n)=prod(i=1,n,if((i+n)%2,1,polcyclo(3^i,1+x)));
B(n)=prod(i=1,n-1,if((i+n)%2,polcyclo(3^i,x),1));

\\ Select by rank bounds only. Audit every ambiguous interval with a
\\ separate central calculation and reject any unclassified candidate.
selection(limit)={
  my(counts=Map(), selected=List(), total=0);
  for(d=1,limit,if(d%3 && issquarefree(d),
    my(E=ellinit([-d^2,0]), bounds=ellrank(E), key=bounds[1..2], z=0);
    total++;
    require(ellap(E,3)==0 && ellglobalred(E)[2][1]==1,"model");
    mapput(counts,key,if(mapisdefined(counts,key,&z),z+1,1));
    if(bounds[1]!=bounds[2],
      my(delta=quaddisc(d));
      z=sum(i=1,delta,kronecker(delta,i)*mseval(M,phi,[oo,i/delta]))/if(d==delta,1,2);
      print("# unresolved ",d," ",key," central ",z);
      require(key==[0,2] && z!=0,"check rank ambiguity"),
      if(bounds[1]==2,
        require(ellrootno(E)==1,"root number");
        listput(selected,d)
      )
    )
  ));
  print("# tested ",total," rank intervals ",Vec(Mat(counts)[,1])," counts ",Vec(Mat(counts)[,2]));
  Vec(selected)
};

\\ Interpolate at even characters, with 4 as generator. No heights.
row(d,n,u,chi)={
  my(delta=quaddisc(d),b=3^(n+1),g=Mod(4,b),mult=if(delta==d,2,1));
  my(V=vector(3^n,j,my(t=lift(g^(j-1))/b);
      mult*sum(i=1,#u,chi[i]*mseval(M,phi,[oo,t+u[i]/delta]))));
  my(W=Polrev(V),q);
  require(subst(W,x,1)==0 && W%B(n)==0,"zero and opposite factors");
  q=(-1)^(n\2+1)*subst(W\B(n),x,1+x);
  require(valuation(content(q),3)>=0 && valuation(polcoef(q,1),3)>=(n+1)\2,"integrality or linear term");
  q
};

pair(d,n,u,chi)={
  my(a=row(d,n,u,chi),b=row(d,n+2,u,chi),h=valuation(Mod(1,3)*a,x));
  require((b-a)%(x*D(n))==0,"incompatible lifts");
  require(h>=2 && h<poldegree(D(n)),"increase layer");
  require(valuation(Mod(1,3)*b,x)==h,"first unit");
  my(y=lift(Mod(polcoef(a,h),3)),z=lift(Mod(polcoef(b,h),3)));
  require(y==z && z!=0,"leading residue");
  require(valuation(polcoef(a-b,2),3)>=2,"quadratic lift");
  [h,y,lift(Mod(polcoef(b,2),27))]
};

sample(d)={
  my(delta=quaddisc(d),u=select(t->gcd(t,delta)==1,[1..delta]));
  my(chi=apply(t->kronecker(delta,t),u));
  require(sum(i=1,#u,chi[i]*mseval(M,phi,[oo,u[i]/delta]))==0,"central zero");
  my(a=pair(d,3,u,chi),b=pair(d,4,u,chi));
  print(d,",",a[1],",",b[1],",",a[2],",",b[2],",",a[3],",",b[3])
};

main()={
  my(curves=selection(1000));
  print("d,lambda_plus,lambda_minus,first_plus_mod3,first_minus_mod3,quadratic_plus_mod27,quadratic_minus_mod27");
  for(i=1,#curves,sample(curves[i]));
  print("# completed ",#curves," pairs at layers 3,5 and 4,6")
};
main();
