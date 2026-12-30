            int k=0;
            while(k<197 && (!(k%3)||!e[k])) ++k;
            unsigned char info[]={y[0],w[0],(unsigned char)k};
            std::cout.write((char*)info,3);
            if(k==197) continue;
            for(int i=0;i<k;i++) assert(!(i%3)||!y[i]);
            assert(y[k]);
            // Divide the aligned, stripped derivatives E'/A'.
            Row t{},projected{};
            for(int i=0;i<((k==191)?120:std::min(118,311-k));i++){
                int u=(k+i)%3*e[i+k];
                for(int l=0;l<i;l++) u-=t[l]*((k+i-l)%3)*y[k+i-l];
                t[i]=(u*(k%3)*y[k]%3+3)%3;
                if((i+k)%3) projected[i]=e[i+k];
            }
            std::cout.write((char*)projected.data(),6);
            std::cout.write((char*)t.data(),((k==191)?120:std::min(118,311-k)));
