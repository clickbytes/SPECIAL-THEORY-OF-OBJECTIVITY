#include <array>
#include <cstdint>
#include <iomanip>
#include <iostream>

using Real = long double;

int main() {
    std::cout << "numerator,denominator,g,M,m1,m2,m3,m4,variance,binder,second_scalar\n";
    std::cout << std::setprecision(20);
    int numerator, denominator;
    while (std::cin >> numerator >> denominator) {
        const Real f = Real(numerator) / denominator;
        if (f < 0 || f > 1 || denominator <= 0) return 2;
        const Real mu=5-12*f, nu=25+24*f, rho=125-468*f, tau=625+1776*f;
        std::array<Real,4> moment{1,1,1,1};
        Real d=1;
        std::int64_t M=1, target=6;
        int g=1;
        while (g<=9) {
            const Real b=1/Real(M+5), a=M*b;
            const Real a2=a*a,b2=b*b;
            const auto old=moment;
            moment[0]=(a+b*mu)*old[0];
            moment[1]=(a2+2*a*b*mu)*old[1]+b2*nu;
            moment[2]=(a2*a+3*a2*b*mu)*old[2]+(3*a*b2*nu+b2*b*rho)*old[0];
            moment[3]=(a2*a2+4*a2*a*b*mu)*old[3]+(6*a2*b2*nu+4*a*b2*b*rho)*old[1]+b2*b2*tau;
            // Independent scalar recurrence for E[S^2]/M.
            d += ((2*mu-5)*d+nu)*b;
            M+=5;
            if (M==target) {
                const Real variance=moment[1]-moment[0]*moment[0];
                const Real binder=1-moment[3]/(3*moment[1]*moment[1]);
                std::cout << numerator << ',' << denominator << ',' << g << ',' << M;
                for (Real value:moment) std::cout << ',' << value;
                std::cout << ',' << variance << ',' << binder << ',' << d/M << '\n';
                ++g;
                target*=6;
            }
        }
    }
}
