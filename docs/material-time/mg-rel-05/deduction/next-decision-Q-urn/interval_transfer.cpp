#include <cstdint>
#include <iostream>
#include <random>

int main() {
    std::cout << "numerator,denominator,history,Cg7\n";
    constexpr std::uint32_t namespace_id=0x5143414e;
    const std::uint32_t ps[][2]={{1,40},{5,24},{1,2}};
    for (const auto& pair:ps) {
        const auto numerator=pair[0],denominator=pair[1];
        std::uniform_int_distribution<std::uint32_t> flip_draw(0,denominator-1);
        for (std::uint32_t h=1; h<=16000; ++h) {
            std::seed_seq seed{namespace_id,numerator,denominator,h,std::uint32_t(0)};
            std::mt19937_64 rng(seed);
            std::uint64_t M=1,C=1;
            while (M<279936) {
                std::uniform_int_distribution<std::uint64_t> parent_index(0,M-1);
                const bool parent=parent_index(rng)<C;
                const bool flip=flip_draw(rng)<numerator;
                const bool birth=parent^flip;
                C=C-parent+6*birth;
                M+=5;
            }
            std::cout << numerator << ',' << denominator << ',' << h << ',' << C << '\n';
        }
    }
}
