#include <iostream>

long long gcd(long long a, long long b) { return b == 0 ? a : gcd(b, a % b); }

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int t;
    std::cin >> t;
    while (t--) {
        long long a, b;
        std::cin >> a >> b;
        long long g = gcd(a, b);
        std::cout << g << " " << a / g * b << "\n";
    }
}
