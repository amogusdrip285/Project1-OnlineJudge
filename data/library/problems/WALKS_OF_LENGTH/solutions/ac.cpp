#include <bits/stdc++.h>
using namespace std;
using ll = long long;

using Matrix = vector<vector<ll>>;
Matrix times(const Matrix& a, const Matrix& b) {
    int n = a.size(), m = b.size(), k = b[0].size();
    Matrix c(n, vector<ll>(k));
    for (int i = 0; i < n; i++)
        for (int t = 0; t < m; t++)
            for (int j = 0; j < k; j++) c[i][j] = (c[i][j] + a[i][t] * b[t][j]) % 1000000007;
    return c;
}
int main() {
    ll n, m, k;
    cin >> n >> m >> k;
    Matrix roads(n, vector<ll>(n)), ways(1, vector<ll>(n));
    while (m--) {
        int a, b;
        cin >> a >> b;
        roads[a - 1][b - 1]++;
    }
    ways[0][0] = 1;
    for (; k > 0; k /= 2) {
        if (k % 2) ways = times(ways, roads);
        roads = times(roads, roads);
    }
    cout << ways[0][n - 1] << "\n";
}
