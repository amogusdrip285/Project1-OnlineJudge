#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> d(n + 1);
    for (ll& x : d) cin >> x;
    vector<vector<ll>> best(n + 1, vector<ll>(n + 1));
    for (int size = 2; size <= n; size++)
        for (int i = 0; i + size <= n; i++) {
            int j = i + size;
            best[i][j] = LLONG_MAX;
            for (int k = i + 1; k < j; k++)
                best[i][j] = min(best[i][j], best[i][k] + best[k][j] + d[i] * d[k] * d[j]);
        }
    cout << best[0][n] << "\n";
}
