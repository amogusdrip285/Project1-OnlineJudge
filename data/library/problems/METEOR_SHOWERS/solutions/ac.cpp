#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<int>> sectors(n);
    for (int s = 1; s <= m; s++) {
        int owner;
        cin >> owner;
        sectors[owner - 1].push_back(s);
    }
    vector<ll> wish(n);
    for (ll& p : wish) cin >> p;
    vector<array<int, 3>> showers(k);
    for (auto& [l, r, a] : showers) cin >> l >> r >> a;
    vector<int> low(n, 1), high(n, k + 1);
    while (true) {
        vector<vector<int>> check(k + 1);
        bool open = false;
        for (int i = 0; i < n; i++)
            if (low[i] < high[i]) check[(low[i] + high[i]) / 2].push_back(i), open = true;
        if (!open) break;
        vector<ll> tree(m + 2);
        auto add = [&](int i, ll a) {
            for (; i <= m; i += i & -i) tree[i] += a;
        };
        for (int t = 1; t <= k; t++) {
            auto [l, r, a] = showers[t - 1];
            add(l, a), add(r + 1, -a);
            if (l > r) add(1, a);
            for (int c : check[t]) {
                ll dust = 0;
                for (int s : sectors[c]) {
                    for (int i = s; i > 0; i -= i & -i) dust += tree[i];
                    if (dust >= wish[c]) break;
                }
                if (dust >= wish[c]) high[c] = t;
                else low[c] = t + 1;
            }
        }
    }
    for (int x : low) cout << (x > k ? -1 : x) << "\n";
}
