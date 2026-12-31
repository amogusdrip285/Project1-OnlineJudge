#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    int size = n + m + 2, s = n + m, t = s + 1;
    vector<vector<ll>> left(size, vector<ll>(size));
    ll profit = 0;
    for (int i = 0; i < n; i++) cin >> left[s][i], profit += left[s][i];
    for (int j = 0; j < m; j++) cin >> left[n + j][t];
    for (int i = 0; i < n; i++) {
        int k, j;
        cin >> k;
        while (k--) cin >> j, left[i][n + j - 1] = 1e18;
    }
    while (true) {
        vector<int> from(size, -1);
        queue<int> todo{{s}};
        from[s] = s;
        while (!todo.empty() && from[t] < 0) {
            int x = todo.front();
            todo.pop();
            for (int y = 0; y < size; y++)
                if (left[x][y] > 0 && from[y] < 0) from[y] = x, todo.push(y);
        }
        if (from[t] < 0) break;
        ll flow = LLONG_MAX;
        for (int x = t; x != s; x = from[x]) flow = min(flow, left[from[x]][x]);
        for (int x = t; x != s; x = from[x]) left[from[x]][x] -= flow, left[x][from[x]] += flow;
        profit -= flow;
    }
    cout << profit << "\n";
}
