#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m, best = 0;
    cin >> n >> m;
    vector<vector<int>> side(n + 1, vector<int>(m + 1));
    for (int i = 1; i <= n; i++) {
        string row;
        cin >> row;
        for (int j = 1; j <= m; j++)
            if (row[j - 1] == '.') {
                side[i][j] = 1 + min({side[i - 1][j], side[i][j - 1], side[i - 1][j - 1]});
                best = max(best, side[i][j]);
            }
    }
    cout << best << "\n";
}
