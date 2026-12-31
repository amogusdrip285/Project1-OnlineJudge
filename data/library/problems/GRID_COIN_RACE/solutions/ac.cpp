#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> a(n, vector<int>(m));
    for (auto& row : a)
        for (int& x : row) cin >> x;
    vector<vector<int>> lead(n, vector<int>(m));
    for (int y = n - 1; y >= 0; y--)
        for (int x = m - 1; x >= 0; x--) {
            if (y == n - 1 && x == m - 1) continue;
            int best = INT_MIN;
            if (y + 1 < n) best = max(best, a[y + 1][x] - lead[y + 1][x]);
            if (x + 1 < m) best = max(best, a[y][x + 1] - lead[y][x + 1]);
            lead[y][x] = best;
        }
    cout << lead[0][0] << "\n";
}
