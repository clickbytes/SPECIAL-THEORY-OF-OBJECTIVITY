#include <cstdint>
#include <iostream>
#include <random>

int main() {
    std::cout << "history,Cg3,Cg5,Cg7\n";
    constexpr std::uint32_t namespace_id=0x5143414c;
    for (std::uint32_t h=1; h<=16000; ++h) {
        std::seed_seq seed{namespace_id,h,std::uint32_t(0)};
        std::mt19937_64 rng(seed);
        std::uint64_t M=1,C=1;
        std::cout << h;
        while (M<279936) {
            std::uniform_int_distribution<std::uint64_t> parent_index(0,M-1);
            const bool parent=parent_index(rng)<C;
            const bool flip=(rng()&7)==0;
            const bool birth=parent^flip;
            C=C-parent+6*birth;
            M+=5;
            if (M==216 || M==7776 || M==279936) std::cout << ',' << C;
        }
        std::cout << '\n';
    }
}
