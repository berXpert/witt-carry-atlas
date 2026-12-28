read("research/signed/retention/retention.gp");
paircheck(s)={
 need(s%11==4 && s%23==5,"residues");
 my(M=obmat([11,23],s));
 need(M==[0,1;2,0],"ordered pair");
 print(s," ",M)
};
paircheck(s1);
paircheck(1193318069123916/145060233022075);
