#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int t;
    cin >> t;
    while (t--) {
        string a, b, c;
        cin >> a >> b >> c;
        int n = a.size(), m = b.size();
        if (n + m != (int)c.size()) {
            cout << "NO\n";
            continue;
        }
        vector<vector<bool>> can(n + 1, vector<bool>(m + 1));
        for (int i = 0; i <= n; i++)
            for (int j = 0; j <= m; j++)
                can[i][j] = i + j == 0 || (i > 0 && can[i - 1][j] && a[i - 1] == c[i + j - 1]) || (j > 0 && can[i][j - 1] && b[j - 1] == c[i + j - 1]);
        cout << (can[n][m] ? "YES" : "NO") << "\n";
    }
}
