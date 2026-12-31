#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    std::cin >> n >> q;
    std::vector<std::vector<int>> low(1, std::vector<int>(n));
    for (int &x : low[0]) std::cin >> x;
    for (int k = 1; 1 << k <= n; k++) {
        low.push_back(std::vector<int>(n - (1 << k) + 1));
        for (size_t i = 0; i < low[k].size(); i++)
            low[k][i] = std::min(low[k - 1][i], low[k - 1][i + (1 << (k - 1))]);
    }
    while (q--) {
        int l, r, k = 0;
        std::cin >> l >> r;
        while (2 << k <= r - l + 1) k++;
        std::cout << std::min(low[k][l - 1], low[k][r - (1 << k)]) << "\n";
    }
}
