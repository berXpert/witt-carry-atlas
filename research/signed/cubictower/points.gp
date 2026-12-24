f=y^3-3*y+1;t=Mod(y,f);K=nfinit(f);
elt(v)=Mod(Polrev(v,y),f);
coords(a)=vector(3,i,polcoef(lift(a),i-1));
proof(d,A,B)={
  my(R=nfroots(K,x^2-d*A*B*(A^2-B^2)));
  if(#R!=2,error("square root"));
  print([d,coords(A),coords(B),coords(R[1])])
};
m=elt([-7148308,25631545,-13841170]);l=elt([-201162,514761,-205946]);
proof(299,(m+l)^2,4*l*m)
rows=readvec("research/signed/cubicgains/hits.txt");
for(i=1,#rows,my(r=rows[i]);proof(r[1],elt(r[2]),elt(r[3])))
quit
