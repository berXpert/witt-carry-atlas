#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
int main(){
    std::string w;
    while(std::cin>>w){
        assert(w.size()==17);
        for(const auto& r:compute(w,34992,2)){
            for(U a:r)std::cout<<char('0'+a);
            std::cout<<" ";
        }
        std::cout<<std::endl;
    }
}
