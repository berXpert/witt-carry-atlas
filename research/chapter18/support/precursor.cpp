// Variant of ../record/precursor.cpp. Two padding slots, 20-digit precursor.
// Each packed coefficient is bounded by 2^16 * 3^46 < 2^128.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"

int main() {
    for (const std::string v : {"12111111212220122011","12111121212220122011",
                                "21222212121110211022","21222222121110211022"}) {
        assert(v.size()==20);
        std::cout << v << '\n';
        for (const auto& row : compute(v,265*243,2)) {
            for (auto x : row) std::cout << char('0'+x);
            std::cout << '\n';
        }
    }
}
