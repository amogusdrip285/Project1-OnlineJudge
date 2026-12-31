#include <iostream>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    long long n, ones[20] = {}, total = 0;
    std::cin >> n;
    for (int i = 0; i < n; i++) {
        int x;
        std::cin >> x;
        for (int b = 0; b < 20; b++) ones[b] += x >> b & 1;
    }
    for (int b = 0; b < 20; b++) total += ones[b] * (n - ones[b]) << b;
    std::cout << total << "\n";
}
