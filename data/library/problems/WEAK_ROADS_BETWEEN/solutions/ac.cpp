#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    vector<vector<pair<int, int>>> next(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back({b, i});
        next[b].push_back({a, i});
    }
    vector<int> number(n + 1), low(n + 1), depth(n + 1), weak(n + 1), order{1};
    vector<vector<int>> up(17, vector<int>(n + 1, 1));
    vector<size_t> step(n + 1);
    vector<pair<int, int>> stack{{1, -1}};
    number[1] = low[1] = 1;
    while (!stack.empty()) {
        auto [x, road] = stack.back();
        if (step[x] < next[x].size()) {
            auto [y, id] = next[x][step[x]++];
            if (id == road) continue;
            if (number[y]) {
                low[x] = min(low[x], number[y]);
            } else {
                order.push_back(y);
                number[y] = low[y] = order.size();
                up[0][y] = x;
                depth[y] = depth[x] + 1;
                stack.push_back({y, id});
            }
            continue;
        }
        stack.pop_back();
        if (!stack.empty()) low[stack.back().first] = min(low[stack.back().first], low[x]);
    }
    for (int x : order)
        if (x != 1) weak[x] = weak[up[0][x]] + (low[x] == number[x]);
    for (int k = 1; k < 17; k++)
        for (int x = 1; x <= n; x++) up[k][x] = up[k - 1][up[k - 1][x]];
    while (q--) {
        int a, b;
        cin >> a >> b;
        int x = a, y = b;
        if (depth[x] < depth[y]) swap(x, y);
        for (int k = 16; k >= 0; k--)
            if (depth[x] - (1 << k) >= depth[y]) x = up[k][x];
        for (int k = 16; k >= 0; k--)
            if (up[k][x] != up[k][y]) x = up[k][x], y = up[k][y];
        if (x != y) x = up[0][x];
        cout << weak[a] + weak[b] - 2 * weak[x] << "\n";
    }
}
