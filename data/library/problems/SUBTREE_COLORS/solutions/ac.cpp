#include <iostream>
#include <set>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<std::set<int>> colors(n + 1);
    for (int i = 1; i <= n; i++) {
        int c;
        std::cin >> c;
        colors[i].insert(c);
    }
    std::vector<std::vector<int>> near(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        std::cin >> a >> b;
        near[a].push_back(b);
        near[b].push_back(a);
    }
    std::vector<int> parent(n + 1), order = {1}, answer(n + 1);
    for (size_t i = 0; i < order.size(); i++)
        for (int b : near[order[i]])
            if (b != parent[order[i]]) {
                parent[b] = order[i];
                order.push_back(b);
            }
    for (int i = n - 1; i >= 0; i--) {
        int a = order[i], p = parent[a];
        answer[a] = (int)colors[a].size();
        if (colors[p].size() < colors[a].size()) std::swap(colors[p], colors[a]);
        colors[p].insert(colors[a].begin(), colors[a].end());
        colors[a].clear();
    }
    for (int i = 1; i <= n; i++) std::cout << answer[i] << (i < n ? " " : "\n");
}
