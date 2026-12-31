// Wrong: the answer for m = 1 must be 0.
#include <iostream>

int main() {
    int t;
    std::cin >> t;
    while (t--) {
        long long a, b, m;
        std::cin >> a >> b >> m;
        long long result = 1;
        a %= m;
        for (; b > 0; b /= 2) {
            if (b % 2 == 1) result = result * a % m;
            a = a * a % m;
        }
        std::cout << result << "\n";
    }
}
