#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<int>> d(n + 2, vector<int>(m + 2));
    while (k--) {
        int y1, x1, y2, x2;
        cin >> y1 >> x1 >> y2 >> x2;
        d[y1][x1]++;
        d[y1][x2 + 1]--;
        d[y2 + 1][x1]--;
        d[y2 + 1][x2 + 1]++;
    }
    int sunny = 0, darkest = 0;
    for (int y = 1; y <= n; y++)
        for (int x = 1; x <= m; x++) {
            d[y][x] += d[y - 1][x] + d[y][x - 1] - d[y - 1][x - 1];
            sunny += d[y][x] == 0;
            darkest = max(darkest, d[y][x]);
        }
    cout << sunny << " " << darkest << "\n";
}
