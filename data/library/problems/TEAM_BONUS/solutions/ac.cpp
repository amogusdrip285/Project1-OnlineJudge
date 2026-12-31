#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> children(n + 1);
    for (int i = 2; i <= n; i++) {
        int boss;
        cin >> boss;
        children[boss].push_back(i);
    }
    vector<int> in(n + 1), out(n + 1), todo{1};
    int time = 0;
    while (!todo.empty()) {
        int x = todo.back();
        todo.pop_back();
        if (x < 0) {
            out[-x] = time;
            continue;
        }
        in[x] = ++time;
        todo.push_back(-x);
        for (int y : children[x]) todo.push_back(y);
    }
    vector<ll> tree(n + 2);
    auto add = [&](int i, ll v) {
        for (; i <= n; i += i & -i) tree[i] += v;
    };
    while (q--) {
        int kind, x;
        cin >> kind >> x;
        if (kind == 1) {
            ll v;
            cin >> v;
            add(in[x], v);
            add(out[x] + 1, -v);
        } else {
            ll sum = 0;
            for (int i = in[x]; i > 0; i -= i & -i) sum += tree[i];
            cout << sum << "\n";
        }
    }
}
