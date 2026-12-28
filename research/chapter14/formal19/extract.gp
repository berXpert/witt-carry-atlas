read("research/chapter14/rank18/replace.gp");
need(lead[1..18,1..18]*lead[1..18,1..18]^-1==matid(18),"leading minor");
print("leading block ",lift(lead));
