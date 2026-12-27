// Use only with the fixed 22-digit precursor and two padding slots.
// Each packed convolution coefficient is bounded by 2^18 * 3^50 < 2^128.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"

int main() {
    const std::string v = "1212121211111220211022";
    assert(v.size()==22);
    for (const auto& row : compute(v,265*729,2)) {
        for (auto x : row) std::cout << char('0'+x);
        std::cout << '\n';
    }
}
