#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<int> parent(n + 1), depth(n + 1), size(n + 1, 1), heavy(n + 1), head(n + 1), pos(n + 1), order{1};
    for (int i = 0; i < (int)order.size(); i++)
        for (int y : next[order[i]])
            if (y != parent[order[i]]) parent[y] = order[i], depth[y] = depth[order[i]] + 1, order.push_back(y);
    size[0] = 0;
    for (int i = n - 1; i > 0; i--) {
        int x = order[i], p = parent[x];
        size[p] += size[x];
        if (size[x] > size[heavy[p]] || !heavy[p]) heavy[p] = x;
    }
    int time = 0;
    for (int x : order)
        if (x == 1 || heavy[parent[x]] != x)
            for (int y = x; y; y = heavy[y]) head[y] = x, pos[y] = ++time;
    // Two Fenwick trees: adding to a range and summing a range.
    vector<ll> one(n + 2), two(n + 2);
    auto add = [&](int from, ll v) {
        for (int i = from; i <= n; i += i & -i) one[i] += v, two[i] += v * (from - 1);
    };
    auto sum = [&](int to) {
        ll a = 0, b = 0;
        for (int i = to; i > 0; i -= i & -i) a += one[i], b += two[i];
        return a * to - b;
    };
    while (q--) {
        int kind, a, b;
        ll v = 0, total = 0;
        cin >> kind >> a >> b;
        if (kind == 1) cin >> v;
        auto range = [&](int l, int r) {
            if (kind == 1) add(l, v), add(r + 1, -v);
            else total += sum(r) - sum(l - 1);
        };
        while (head[a] != head[b]) {
            if (depth[head[a]] < depth[head[b]]) swap(a, b);
            range(pos[head[a]], pos[a]);
            a = parent[head[a]];
        }
        range(min(pos[a], pos[b]), max(pos[a], pos[b]));
        if (kind == 2) cout << total << "\n";
    }
}
