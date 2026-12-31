#include <bits/stdc++.h>
using namespace std;
using ll = long long;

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
    vector<int> size(n + 1);
    // All nodes reached from x (node, parent, distance), parents first
    auto collect = [&](int x, int start) {
        vector<array<int, 3>> nodes{{x, 0, start}};
        for (size_t i = 0; i < nodes.size(); i++) {
            auto [y, parent, d] = nodes[i];
            for (auto [z, w] : next[y])
                if (z != parent && !gone[z]) nodes.push_back({z, y, d + w});
        }
        return nodes;
    };
    auto pairs = [&](const vector<array<int, 3>>& nodes) {
        vector<int> d;
        for (auto& node : nodes) d.push_back(node[2]);
        sort(d.begin(), d.end());
        ll count = 0;
        for (int i = 0, j = d.size() - 1; i < j;) {
            if (d[i] + d[j] <= k) count += j - i++;
            else j--;
        }
        return count;
    };
    ll total = 0;
    vector<int> todo{1};
    while (!todo.empty()) {
        auto nodes = collect(todo.back(), 0);
        todo.pop_back();
        int center = 0, all = nodes.size();
        for (auto& node : nodes) size[node[0]] = 1;
        for (int i = all - 1; i >= 0 && center == 0; i--) {
            auto [x, parent, d] = nodes[i];
            if (2 * size[x] >= all) center = x;
            size[parent] += size[x];
        }
        size[0] = 0;
        total += pairs(collect(center, 0));
        gone[center] = true;
        for (auto [y, w] : next[center]) {
            if (gone[y]) continue;
            total -= pairs(collect(y, w));
            todo.push_back(y);
        }
    }
    cout << total << "\n";
}
