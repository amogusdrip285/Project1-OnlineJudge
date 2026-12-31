#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m, k;
    std::cin >> n >> m >> k;
    std::vector<int> order(k), distance(n + 1, -1);
    for (int &shop : order) {
        std::cin >> shop;
        distance[shop] = 0;
    }
    std::vector<std::vector<int>> near(n + 1);
    while (m--) {
        int a, b;
        std::cin >> a >> b;
        near[a].push_back(b);
        near[b].push_back(a);
    }
    for (size_t i = 0; i < order.size(); i++)
        for (int b : near[order[i]])
            if (distance[b] < 0) {
                distance[b] = distance[order[i]] + 1;
                order.push_back(b);
            }
    for (int i = 1; i <= n; i++) std::cout << distance[i] << (i < n ? " " : "\n");
}
