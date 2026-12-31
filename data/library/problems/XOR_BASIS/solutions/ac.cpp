#include <iostream>

long long basis[60];

long long reduce(long long x) {
    for (int bit = 59; bit >= 0; bit--)
        if ((x >> bit & 1) && basis[bit]) x ^= basis[bit];
    return x;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    long long x, results = 1;
    std::cin >> n >> q;
    while (n--) {
        std::cin >> x;
        x = reduce(x);
        if (x) {
            basis[63 - __builtin_clzll(x)] = x;
            results *= 2;
        }
    }
    std::cout << results << "\n";
    while (q--) {
        std::cin >> x;
        std::cout << (reduce(x) ? "NO" : "YES") << "\n";
    }
}
