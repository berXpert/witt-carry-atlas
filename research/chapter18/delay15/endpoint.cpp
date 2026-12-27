// Fixed 19-digit controls, plus two padding slots.
// Each packed coefficient is below 2^17 * 3^44 < 2^128.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"

int main() {
    for (const std::string w : {"2111121221121211111","2111121221121211112"}) {
        assert(w.size()==19);
        std::cout<<w;
        for(const auto &row : compute(w,101578,2)) {
            std::cout<<' ';
            for(auto x : row) std::cout<<char('0'+x);
        }
        std::cout<<'\n';
    }
}
