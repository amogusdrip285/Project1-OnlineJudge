#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

struct Visit {
    int node, cable;
    size_t next;
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    std::cin >> n >> m;
    std::vector<std::vector<std::pair<int, int>>> near(n + 1);
    for (int i = 1; i <= m; i++) {
        int a, b;
        std::cin >> a >> b;
        near[a].push_back({b, i});
        near[b].push_back({a, i});
    }
    std::vector<int> entered(n + 1), low(n + 1), critical;
    int clock = 0;
    for (int s = 1; s <= n; s++) {
        if (entered[s]) continue;
        entered[s] = low[s] = ++clock;
        std::vector<Visit> stack = {{s, 0, 0}};
        while (!stack.empty()) {
            Visit &v = stack.back();
            int a = v.node;
            if (v.next < near[a].size()) {
                auto [b, cable] = near[a][v.next++];
                if (cable == v.cable) continue;
                if (entered[b]) {
                    low[a] = std::min(low[a], entered[b]);
                } else {
                    entered[b] = low[b] = ++clock;
                    stack.push_back({b, cable, 0});
                }
                continue;
            }
            int cable = v.cable;
            stack.pop_back();
            if (stack.empty()) continue;
            int up = stack.back().node;
            low[up] = std::min(low[up], low[a]);
            if (low[a] > entered[up]) critical.push_back(cable);
        }
    }
    std::sort(critical.begin(), critical.end());
    std::cout << critical.size() << "\n";
    for (size_t i = 0; i < critical.size(); i++) std::cout << (i ? " " : "") << critical[i];
    std::cout << "\n";
}
