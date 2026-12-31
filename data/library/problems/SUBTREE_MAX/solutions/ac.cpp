#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> money(n + 1), parent(n + 1), order{1}, size(n + 1, 1), start(n + 1);
    vector<vector<int>> below(n + 1);
    for (int i = 1; i <= n; i++) cin >> money[i];
    for (int i = 2; i <= n; i++) cin >> parent[i], below[parent[i]].push_back(i);
    for (int i = 0; i < n; i++)
        for (int y : below[order[i]]) order.push_back(y);
    for (int i = n - 1; i > 0; i--) size[parent[order[i]]] += size[order[i]];
    for (int x : order) {
        int place = start[x] + 1;
        for (int y : below[x]) start[y] = place, place += size[y];
    }
    vector<int> tree(2 * n);
    for (int i = 1; i <= n; i++) tree[n + start[i]] = money[i];
    for (int i = n - 1; i > 0; i--) tree[i] = max(tree[2 * i], tree[2 * i + 1]);
    while (q--) {
        int kind, x, v;
        cin >> kind >> x;
        if (kind == 1) {
            cin >> v;
            int i = n + start[x];
            for (tree[i] = v; i > 1; i /= 2) tree[i / 2] = max(tree[i], tree[i ^ 1]);
        } else {
            int best = 0;
            for (int l = n + start[x], r = l + size[x]; l < r; l /= 2, r /= 2) {
                if (l & 1) best = max(best, tree[l++]);
                if (r & 1) best = max(best, tree[--r]);
            }
            cout << best << "\n";
        }
    }
}
