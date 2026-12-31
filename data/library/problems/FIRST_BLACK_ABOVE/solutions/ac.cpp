#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> parent(n + 1), size(n + 1, 1), depth(n + 1), heavy(n + 1), top(n + 1), order{1};
    vector<vector<int>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    for (int i = 0; i < n; i++)
        for (int y : next[order[i]])
            if (y != parent[order[i]]) parent[y] = order[i], depth[y] = depth[order[i]] + 1, order.push_back(y);
    for (int i = n - 1; i > 0; i--) {
        int x = order[i], p = parent[x];
        size[p] += size[x];
        if (heavy[p] == 0 || size[x] > size[heavy[p]]) heavy[p] = x;
    }
    for (int x : order) top[x] = heavy[parent[x]] == x ? top[parent[x]] : x;
    vector<set<pair<int, int>>> black(n + 1);  // for each chain: depth and node
    while (q--) {
        int kind, x;
        cin >> kind >> x;
        if (kind == 1) {
            pair<int, int> node{depth[x], x};
            if (!black[top[x]].erase(node)) black[top[x]].insert(node);
        } else {
            int first = -1;
            for (; x != 0; x = parent[top[x]]) {
                auto& chain = black[top[x]];
                if (!chain.empty() && chain.begin()->first <= depth[x]) first = chain.begin()->second;
            }
            cout << first << "\n";
        }
    }
}
