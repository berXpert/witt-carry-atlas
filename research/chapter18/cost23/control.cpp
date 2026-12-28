// 19 digits and 2 responses. Packed product bound 2^17 * 3^44 < 2^128.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
int main() {
    std::string w;
    int cap,n;
    while(std::cin>>w>>cap>>n){
        assert(w.size()==19 && cap==116000 && n==2);
        for(const auto& row:compute(w,cap,n)){
            for(auto x:row)std::cout<<char('0'+x);
            std::cout<<' ';
        }
        std::cout<<std::endl;
    }
}
