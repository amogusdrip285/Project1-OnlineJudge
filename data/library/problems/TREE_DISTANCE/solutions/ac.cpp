#include <iostream>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    std::cin >> n >> q;
    std::vector<std::vector<int>> near(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        std::cin >> a >> b;
        near[a].push_back(b);
        near[b].push_back(a);
    }
    std::vector<std::vector<int>> up(17, std::vector<int>(n + 1, 1));
    std::vector<int> depth(n + 1), order = {1};
    for (size_t i = 0; i < order.size(); i++) {
        int a = order[i];
        for (int k = 1; k < 17; k++) up[k][a] = up[k - 1][up[k - 1][a]];
        for (int b : near[a])
            if (b != up[0][a]) {
                up[0][b] = a;
                depth[b] = depth[a] + 1;
                order.push_back(b);
            }
    }
    while (q--) {
        int a, b;
        std::cin >> a >> b;
        int total = depth[a] + depth[b];
        if (depth[a] < depth[b]) std::swap(a, b);
        for (int k = 16; k >= 0; k--)
            if (depth[a] - (1 << k) >= depth[b]) a = up[k][a];
        for (int k = 16; k >= 0; k--)
            if (up[k][a] != up[k][b]) {
                a = up[k][a];
                b = up[k][b];
            }
        if (a != b) a = up[0][a];
        std::cout << total - 2 * depth[a] << "\n";
    }
}
