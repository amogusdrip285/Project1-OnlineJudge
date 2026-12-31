#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    vector<vector<ll>> s(n + 2, vector<ll>(m + 2));
    while (q--) {
        int a, b, c, d, x;
        cin >> a >> b >> c >> d >> x;
        s[a][b] += x;
        s[a][d + 1] -= x;
        s[c + 1][b] -= x;
        s[c + 1][d + 1] += x;
    }
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            s[i][j] += s[i - 1][j] + s[i][j - 1] - s[i - 1][j - 1];
            cout << s[i][j] << " ";
        }
        cout << "\n";
    }
}
