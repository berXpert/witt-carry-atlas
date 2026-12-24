\\ Four further lower bounds from cubic Kummer classes alone.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
f=y^3-3*y+1;
t=Mod(y,f);
elt(v)=Mod(Polrev(v,y),f);
sg(u)=subst(lift(u),y,t^2-2);
rational(d)={
  if(d==299,return([[637,14196],[-19044/169,6459090/2197]]));
  if(d==731,return([[25857/16,3708159/64],[48841/64,3099525/512]]));
  if(d==1073,return([[21025/9,2708020/27],[-7590025/1481089,-4378219474860/1802485313]]));
  if(d==1178,return([[1900,64980],[22941702/5041,106140064800/357911]]));
  error("twist")
};
twist(rec)={
  my(d=rec[1],A=elt(rec[2]),B=elt(rec[3]),C=elt(rec[4]),E=ellinit([-d^2,0]),P,pts,M=matrix(0,4));
  P=[d*A/B,d*C/B^2]; pts=concat(rational(d),[P,apply(sg,P)]);
  require(vecmin(apply(U->ellisoncurve(E,U),pts)),"point");
  forprime(p=5,500,
    if(p%9!=8 || p%4!=3 || d%p==0 || denominator(lift(pts),1)%p==0,next());
    my(H=ellinit(E,p),m=ellcard(H),R=polrootsmod(f,p));
    require(#R==3 && m%3==0,"split");
    for(i=1,#R,
      my(V=apply(U->ellmul(H,subst(lift(U),y,R[i]),m/3),pts),Z=[0],row,M1);
      for(j=1,#V,if(V[j]!=[0],Z=V[j];break));
      if(Z==[0],next());
      row=apply(U->if(U==[0],0,if(U==Z,1,2)),V);
      require(ellmul(H,Z,3)==[0] && apply(j->ellmul(H,Z,j),row)==V,"projection");
      M1=matconcat([M;Mat(row)]);
      if(matrank(Mod(M1,3))>matsize(M)[1],M=M1;print([d,p,m,lift(R[i]),lift(Z),row]))
    );
    if(matsize(M)[1]==4,break)
  );
  require(matrank(Mod(M,3))==4,"four independent classes");
  print(d," cubic Kummer rank at least four")
};
rows=readvec("research/signed/cubictower/points.txt");
require(vecsort(apply(r->r[1],rows))==[299,731,1073,1178],"twists");
for(i=1,#rows,twist(rows[i]));
quit
