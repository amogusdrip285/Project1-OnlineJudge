#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> up(17, vector<int>(n + 1)), children(n + 1), level(n + 1);
    for (int i = 2; i <= n; i++) cin >> up[0][i], children[up[0][i]].push_back(i);
    for (int k = 1; k < 17; k++)
        for (int i = 1; i <= n; i++) up[k][i] = up[k - 1][up[k - 1][i]];
    vector<int> in(n + 1), out(n + 1), depth(n + 1), todo{1};
    int time = 0;
    while (!todo.empty()) {
        int x = todo.back();
        todo.pop_back();
        if (x < 0) {
            out[-x] = time;
            continue;
        }
        in[x] = ++time;
        level[depth[x]].push_back(time);
        todo.push_back(-x);
        for (int y : children[x]) depth[y] = depth[x] + 1, todo.push_back(y);
    }
    while (q--) {
        int x, k;
        cin >> x >> k;
        int d = depth[x];
        for (int bit = 0; bit < 17; bit++)
            if (k >> bit & 1) x = up[bit][x];
        if (x == 0) {
            cout << "0\n";
            continue;
        }
        auto& row = level[d];
        cout << upper_bound(row.begin(), row.end(), out[x]) - lower_bound(row.begin(), row.end(), in[x]) - 1 << "\n";
    }
}
