#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    vector<array<int, 3>> roads(m);
    for (auto& [w, a, b] : roads) cin >> a >> b >> w;
    sort(roads.rbegin(), roads.rend());
    vector<vector<int>> members(n + 1), limit(n + 1, vector<int>(n + 1, -1));
    vector<int> group(n + 1);
    for (int i = 1; i <= n; i++) members[i] = {i}, group[i] = i;
    for (auto [w, a, b] : roads) {
        a = group[a], b = group[b];
        if (a == b) continue;
        for (int x : members[a])
            for (int y : members[b]) limit[x][y] = limit[y][x] = w;
        if (members[a].size() < members[b].size()) swap(a, b);
        for (int y : members[b]) group[y] = a, members[a].push_back(y);
        members[b].clear();
    }
    while (q--) {
        int a, b;
        cin >> a >> b;
        cout << limit[a][b] << "\n";
    }
}
