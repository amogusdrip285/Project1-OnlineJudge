#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> sum(n + 1);
    for (int i = 1; i <= n; i++) cin >> sum[i], sum[i] += sum[i - 1];
    // cost[l][r] for the numbers l to r; empty ranges cost 0
    vector<vector<ll>> cost(n + 2, vector<ll>(n + 1));
    vector<vector<int>> root(n + 2, vector<int>(n + 1));
    for (int l = n; l >= 1; l--) {
        cost[l][l] = sum[l] - sum[l - 1];
        root[l][l] = l;
        for (int r = l + 1; r <= n; r++) {
            ll best = LLONG_MAX;
            for (int m = root[l][r - 1]; m <= root[l + 1][r]; m++) {
                ll c = (m > l ? cost[l][m - 1] : 0) + (m < r ? cost[m + 1][r] : 0);
                if (c < best) best = c, root[l][r] = m;
            }
            cost[l][r] = best + sum[r] - sum[l - 1];
        }
    }
    cout << cost[1][n] << "\n";
}
