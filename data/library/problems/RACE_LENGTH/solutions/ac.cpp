#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Node {
    int x, parent, d, roads;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<vector<pair<int, int>>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b, w;
        cin >> a >> b >> w;
        next[a].push_back({b, w});
        next[b].push_back({a, w});
    }
    vector<bool> gone(n + 1);
    vector<int> size(n + 1), fewest(k + 1, n);
    int best = n;
    auto collect = [&](Node start, bool all) {
        vector<Node> nodes{start};
        for (size_t i = 0; i < nodes.size(); i++) {
            Node v = nodes[i];
            for (auto [y, w] : next[v.x])
                if (y != v.parent && !gone[y] && (all || v.d + w <= k)) nodes.push_back({y, v.x, all ? 0 : v.d + w, v.roads + 1});
        }
        return nodes;
    };
    vector<int> todo{1};
    while (!todo.empty()) {
        auto nodes = collect({todo.back(), 0, 0, 0}, true);
        todo.pop_back();
        int center = 0, all = nodes.size();
        for (Node& v : nodes) size[v.x] = 1;
        for (int i = all - 1; i >= 0 && center == 0; i--) {
            if (2 * size[nodes[i].x] >= all) center = nodes[i].x;
            size[nodes[i].parent] += size[nodes[i].x];
        }
        gone[center] = true;
        vector<int> used{0};
        fewest[0] = 0;
        for (auto [y, w] : next[center]) {
            if (gone[y]) continue;
            todo.push_back(y);
            if (w > k) continue;
            auto part = collect({y, center, w, 1}, false);
            for (Node& v : part) best = min(best, v.roads + fewest[k - v.d]);
            for (Node& v : part) fewest[v.d] = min(fewest[v.d], v.roads), used.push_back(v.d);
        }
        for (int d : used) fewest[d] = n;
    }
    cout << (best == n ? -1 : best) << "\n";
}
