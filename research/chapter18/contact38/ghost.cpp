// These tests need at most 2916 coefficients and 35 stages.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
int main(){
    std::string w;
    int cap;
    while(std::cin>>w>>cap){
        assert(cap>=1 && cap<2916 && w.size()+2<=35);
        for(const auto& r:compute(w,cap,2)){
            for(U a:r)std::cout<<char('0'+a);
            std::cout<<" ";
        }
        std::cout<<std::endl;
    }
}
