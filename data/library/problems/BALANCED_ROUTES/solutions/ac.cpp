#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    string colour;
    cin >> n >> colour;
    vector<vector<int>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    auto value = [&](int x) { return colour[x - 1] == 'B' ? 1 : -1; };
    vector<bool> gone(n + 1);
    vector<int> size(n + 1), count(2 * n + 3);
    int zero = n + 1;
    // Nodes reached from x: node, parent, sum of the way
    auto collect = [&](int x, int parent) {
        vector<array<int, 3>> nodes{{x, parent, value(x)}};
        for (size_t i = 0; i < nodes.size(); i++) {
            auto [y, before, sum] = nodes[i];
            for (int z : next[y])
                if (z != before && !gone[z]) nodes.push_back({z, y, sum + value(z)});
        }
        return nodes;
    };
    ll total = 0;
    vector<int> todo{1};
    while (!todo.empty()) {
        auto nodes = collect(todo.back(), 0);
        todo.pop_back();
        int center = 0, all = nodes.size();
        for (auto& node : nodes) size[node[0]] = 1;
        for (int i = all - 1; i >= 0 && center == 0; i--) {
            auto [x, parent, sum] = nodes[i];
            if (2 * size[x] >= all) center = x;
            size[parent] += size[x];
        }
        gone[center] = true;
        vector<int> used{zero};
        count[zero] = 1;  // the centroid itself, its own value is added once per route
        for (int y : next[center]) {
            if (gone[y]) continue;
            todo.push_back(y);
            auto part = collect(y, center);
            for (auto& node : part) total += count[zero - node[2] - value(center)];
            for (auto& node : part) count[zero + node[2]]++, used.push_back(zero + node[2]);
        }
        for (int i : used) count[i] = 0;
    }
    cout << total << "\n";
}
