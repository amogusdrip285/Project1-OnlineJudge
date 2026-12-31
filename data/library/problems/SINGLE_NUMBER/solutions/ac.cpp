#include <iostream>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    long long result = 0, x;
    while (std::cin >> x) result ^= x;
    std::cout << result << "\n";
}
