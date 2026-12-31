#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m;
    vector<pair<int, int>> roads(m);
    for (auto& [a, b] : roads) cin >> a >> b;
    cin >> q;
    vector<array<int, 3>> asked(q);
    for (auto& [x, y, z] : asked) cin >> x >> y >> z;
    vector<int> low(q, 1), high(q, m), boss(n + 1), size(n + 1);
    auto find = [&](int x) {
        while (boss[x] != x) x = boss[x] = boss[boss[x]];
        return x;
    };
    while (true) {
        vector<vector<int>> check(m + 1);
        bool open = false;
        for (int i = 0; i < q; i++)
            if (low[i] < high[i]) check[(low[i] + high[i]) / 2].push_back(i), open = true;
        if (!open) break;
        iota(boss.begin(), boss.end(), 0);
        fill(size.begin(), size.end(), 1);
        for (int t = 1; t <= m; t++) {
            int a = find(roads[t - 1].first), b = find(roads[t - 1].second);
            if (a != b) {
                if (size[a] < size[b]) swap(a, b);
                boss[b] = a;
                size[a] += size[b];
            }
            for (int i : check[t]) {
                int x = find(asked[i][0]), y = find(asked[i][1]);
                int places = x == y ? size[x] : size[x] + size[y];
                if (places >= asked[i][2]) high[i] = t;
                else low[i] = t + 1;
            }
        }
    }
    for (int x : low) cout << x << "\n";
}
