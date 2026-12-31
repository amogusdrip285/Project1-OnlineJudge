#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> parent(n + 1), order{1}, size(n + 1, 1), start(n + 1);
    vector<vector<int>> below(n + 1);
    for (int i = 2; i <= n; i++) cin >> parent[i], below[parent[i]].push_back(i);
    for (int i = 0; i < n; i++)
        for (int y : below[order[i]]) order.push_back(y);
    for (int i = n - 1; i > 0; i--) size[parent[order[i]]] += size[order[i]];
    start[1] = 1;
    for (int x : order) {
        int place = start[x] + 1;
        for (int y : below[x]) start[y] = place, place += size[y];
    }
    vector<ll> tree(n + 2);
    auto add = [&](int i, ll v) {
        for (; i <= n; i += i & -i) tree[i] += v;
    };
    while (q--) {
        int kind, x, v;
        cin >> kind >> x;
        if (kind == 1) {
            cin >> v;
            add(start[x], v);
            add(start[x] + size[x], -v);
        } else {
            ll sum = 0;
            for (int i = start[x]; i > 0; i -= i & -i) sum += tree[i];
            cout << sum << "\n";
        }
    }
}
