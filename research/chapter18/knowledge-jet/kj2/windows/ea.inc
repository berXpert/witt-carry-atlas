            int d=0;
            while(d<197 && (!(d%3)||!h[d])) ++d;
            if(d!=190 && d!=191) continue;
            for(int i=0;i<d;i++) assert(!(i%3)||(!e[i]&&!y[i]));
            assert(e[d] && y[d]);
            unsigned char info[]={y[0],w[0],h[0],(unsigned char)d};
            std::cout.write((char*)info,4);
            Row t{},projected{};
            for(int i=0;i<324-d;i++){
                int u=(d+i)%3*e[i+d];
                for(int l=0;l<i;l++) u-=t[l]*((d+i-l)%3)*y[d+i-l];
                t[i]=(u*(d%3)*y[d]%3+3)%3;
                if((i+d)%3) projected[i]=e[i+d];
            }
            std::cout.write((char*)projected.data(),30);
            std::cout.write((char*)t.data(),324-d);
