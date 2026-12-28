read("research/signed/retention/retention.gp");
P0=[11,23,397,347,47,61,251,313,1187,4091,10427,49597,349,5783,91393,215459,65413,86399,11593,26293,26893,19391,96457];
R0=[4,5,99,15,9,7,57,45,340,622,2480,11159,162,989,1950,100093,3919,6060,850,4930,1385,758,14774];
classes(P,R,Bside=[23])={
 need(#Set(P)==#P && vecmin(apply(isprime,P)),"distinct primes");
 for(i=1,#P,need(if(setsearch(Bside,P[i]),B(R[i]),A(R[i]))%P[i]==0,"root"));
 vector(#P,i,column(P[i],R[i]))
};
pairing(C)=Mod(matrix(#C,#C,i,j,obstruct(C[i],C[j][1])),3);
C0=classes(P0,R0);N=pairing(C0);z=matker(N)[,1];
need(matrank(N)==22 && matrank(N[1..4,1..4])==4,"common block");
extend21(P,R,side,expected)={
 my(N2=pairing(classes(concat(P0,P),concat(R0,R),if(side,[23],concat([23],P)))));
 need(N2[1..23,1..23]==N && N2[24..25,1..23]*z==0,"same radical");
 need(matrank(N2)==expected,"uniform pair");
 print("pair and extended rank ",[P,R,matrank(N2)])
};
extend21([239,311],[3,20],1,22);
extend21([239,383],[3,4],1,24);
extend21([263,1487],[47,160],0,22);
extend21([263,659],[47,17],0,24);
p=159119451701851541511255584463273601;r=51227838736092869335847100726128368;
P=concat(P0,[p]);R=concat(R0,[r]);
C=classes(P,R);M=pairing(C);
need(M[1..23,1..23]==N && M[24,1..23]*z!=0 && matrank(M)==24,"mark radical");
need(valuation(p-1,3)==61,"level");
D=6*vecprod(P);
smin=lift(chinese(concat([Mod(0,6)],vector(#P,i,Mod(R[i],P[i])))));
a1=3877;a2=18301;r1=456;r2=3230;
Q=concat(P,[a1,a2]);W=concat(R,[r1,r2]);
C2=classes(Q,W);M2=pairing(C2);
adjust=M^-1*M2[1..24,25];
Z=C2[25][1]/prod(i=1,24,C[i][1]^lift(adjust[i]));
T21=M2[25..26,25..26]-M2[25..26,1..24]*M^-1*M2[1..24,25..26];
need(M2[1..24,1..24]==M && matrank(M2)==26 && T21[2,1]==obstruct(C2[26],Z),"adjusted pairing");
print("prescribed Schur and retained rank ",[lift(T21),matrank(M2)]);
j0=74184;s=smin+D*j0;
need(s>=6 && s%6==0 && vector(#Q,i,s%Q[i])==W,"parameter");
aa=A(s)/(D/138*a1*a2);bb=B(s)/23;
ca=read("research/chapter14/rank21/a.cert");cb=read("research/chapter14/rank21/b.cert");
need(ca[1][1]==aa && cb[1][1]==bb && primecertisvalid(ca) && primecertisvalid(cb),"ECPP primes");
all21=concat(Q,[aa,bb]);
need(#Set(all21)==28 && A(s)==aa*D/138*a1*a2 && B(s)==bb*23,"support");
h21=sum(i=1,28,3^(valuation(all21[i]^2-1,3)-1));
need(h21==3^60+105,"weight");
print("CRT ",[smin,D,j0]);
print("A omitted ",aa);
print("B omitted ",bb);
print("weight ",h21);
