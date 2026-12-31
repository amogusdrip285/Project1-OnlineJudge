#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    const int MAX = 1000000;
    std::vector<int> smallest(MAX + 1), primes, count(MAX + 1);
    for (int i = 2; i <= MAX; i++) {
        if (smallest[i] == 0) {
            smallest[i] = i;
            primes.push_back(i);
        }
        for (int p : primes) {
            if (p > smallest[i] || (long long)p * i > MAX) break;
            smallest[p * i] = p;
        }
        count[i] = (int)primes.size();
    }
    int q;
    std::cin >> q;
    while (q--) {
        int l, r;
        std::cin >> l >> r;
        std::cout << count[r] - count[l - 1] << "\n";
    }
}
