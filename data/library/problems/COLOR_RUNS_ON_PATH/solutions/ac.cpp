#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> colour(n + 1), parent(n + 1), size(n + 1, 1), depth(n + 1), heavy(n + 1), top(n + 1), place(n + 1), order{1};
    vector<vector<int>> next(n + 1);
    for (int i = 1; i <= n; i++) cin >> colour[i];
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
    int used = 0;
    for (int x : order)
        if (heavy[parent[x]] != x)
            for (int y = x; y != 0; y = heavy[y]) top[y] = x, place[y] = ++used;
    vector<int> tree(n + 1);  // 1 for a heavy node whose colour differs from its parent
    vector<bool> differs(n + 1);
    auto refresh = [&](int x) {
        if (x == 0 || top[x] == x || differs[x] == (colour[x] != colour[parent[x]])) return;
        differs[x] = !differs[x];
        for (int i = place[x]; i <= n; i += i & -i) tree[i] += differs[x] ? 1 : -1;
    };
    auto up_to = [&](int i) {
        int sum = 0;
        for (; i > 0; i -= i & -i) sum += tree[i];
        return sum;
    };
    for (int x = 1; x <= n; x++) refresh(x);
    while (q--) {
        int kind, a, b;
        cin >> kind >> a >> b;
        if (kind == 1) {
            colour[a] = b;
            refresh(a);
            refresh(heavy[a]);
            continue;
        }
        int blocks = 1;
        while (top[a] != top[b]) {
            if (depth[top[a]] < depth[top[b]]) swap(a, b);
            blocks += up_to(place[a]) - up_to(place[top[a]]);
            blocks += colour[top[a]] != colour[parent[top[a]]];
            a = parent[top[a]];
        }
        blocks += abs(up_to(place[a]) - up_to(place[b]));
        cout << blocks << "\n";
    }
}
