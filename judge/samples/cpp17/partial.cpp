#include <iostream>

// Correct only when both numbers are non-negative -> some tests pass, some fail (PARTIAL).
int main() {
    long long a, b;
    if (std::cin >> a >> b) {
        std::cout << ((a < 0 || b < 0) ? 0 : a + b) << '\n';
    }
    return 0;
}
