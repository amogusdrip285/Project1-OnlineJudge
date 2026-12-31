#include <chrono>
#include <iostream>
#include <random>
#include <unordered_map>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::mt19937_64 random(std::chrono::steady_clock::now().time_since_epoch().count());
    int n, q;
    std::cin >> n >> q;
    std::unordered_map<int, unsigned long long> code;
    std::vector<unsigned long long> prefix(n + 1);
    for (int i = 1; i <= n; i++) {
        int x;
        std::cin >> x;
        auto &c = code[x];
        while (c == 0) c = random();
        prefix[i] = prefix[i - 1] + c;
    }
    while (q--) {
        int a, b, k;
        std::cin >> a >> b >> k;
        bool same = prefix[a + k - 1] - prefix[a - 1] == prefix[b + k - 1] - prefix[b - 1];
        std::cout << (same ? "YES" : "NO") << "\n";
    }
}
