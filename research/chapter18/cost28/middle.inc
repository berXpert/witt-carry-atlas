    void test(const Row& X,const Row& Y,std::string tail,int cut,int prefix,std::string original){
        int d=tail[40]-48;
        int step=1;
        for(int j=0;j<9&&tail[j]=='0'&&tail[j+20]=='0';j++)step*=3;
        for(int k=0;k<cut;k+=step){
            int v=0,t=k;
            for(int j=0;j<20;j++){
                if(t<729)v+=(tail[j]-48)*X[2187+t]+(tail[20+j]-48)*Y[2187+t];
                if(t%3)break;
                t/=3;
            }
            if(v%3){assert(k<40000);hist[40000*d+k]++;return;}
        }
        if(trace)std::cout<<"fail "<<prefix<<" "<<original<<" "<<cut<<"\n";
        assert(false);
    }
};
