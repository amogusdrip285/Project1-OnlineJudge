// Wrong: 32-bit integers overflow for some starting values. Stops if the value goes negative.
#include <iostream>

int main() {
    unsigned n;
    std::cin >> n;
    std::cout << n;
    for (int step = 0; n != 1 && step < 5000; step++) {
        n = n % 2 == 0 ? n / 2 : 3 * n + 1;
        std::cout << " " << n;
    }
    std::cout << "\n";
}
