// Reuse the Atlas evaluator with a larger cap for the long words.
// At most 30 rows and less than 2^18 slots give 2^18 * 3^62 < 2^128.
#define WITT_SUFFIX_NO_MAIN
#include "../../exploration/fast_suffix.cpp"

int main() {
    std::string w;
    int cap,count;
    while (std::cin>>w>>cap>>count) {
        if (w=="-") w.clear();
        if (cap<1 || cap>=200000 || count<1 || count>30 || w.size()+count>30 ||
            w.find_first_not_of("012")!=std::string::npos) return 2;
        for (const auto& r:compute(w,cap,count)) {
            for (U a:r) std::cout<<char('0'+a);
            std::cout<<' ';
        }
        std::cout<<std::endl;
    }
}
