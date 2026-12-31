#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<int>> p(n + 1, vector<int>(m + 1));
    int best = INT_MIN;
    for (int y = 1; y <= n; y++)
        for (int x = 1; x <= m; x++) {
            cin >> p[y][x];
            p[y][x] += p[y - 1][x] + p[y][x - 1] - p[y - 1][x - 1];
            if (y >= k && x >= k) best = max(best, p[y][x] - p[y - k][x] - p[y][x - k] + p[y - k][x - k]);
        }
    cout << best << "\n";
}
