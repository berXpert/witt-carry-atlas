// Fixed input sizes. Each packed slot is below 2^17 * 3^44 < 2^128.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
int main() {
    std::string w;
    int cap,count;
    while (std::cin>>w>>cap>>count) {
        if (count!=2 || w.find_first_not_of("12")!=std::string::npos ||
            !((w.size()==17 && cap==33264) ||
              (w.size()==19 && cap==99792))) return 2;
        for (const auto& r:compute(w,cap,count)) {
            for (U a:r) std::cout<<char('0'+a);
            std::cout<<' ';
        }
        std::cout<<std::endl;
    }
}
