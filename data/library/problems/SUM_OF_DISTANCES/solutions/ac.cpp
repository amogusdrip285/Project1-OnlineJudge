#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<std::vector<int>> near(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        std::cin >> a >> b;
        near[a].push_back(b);
        near[b].push_back(a);
    }
    std::vector<int> parent(n + 1), order = {1};
    std::vector<long long> size(n + 1, 1), sum(n + 1);
    for (size_t i = 0; i < order.size(); i++)
        for (int b : near[order[i]])
            if (b != parent[order[i]]) {
                parent[b] = order[i];
                order.push_back(b);
            }
    for (int i = n - 1; i > 0; i--) {
        size[parent[order[i]]] += size[order[i]];
        sum[1] += size[order[i]];
    }
    for (int i = 1; i < n; i++) sum[order[i]] = sum[parent[order[i]]] + n - 2 * size[order[i]];
    for (int i = 1; i <= n; i++) std::cout << sum[i] << (i < n ? " " : "\n");
}
