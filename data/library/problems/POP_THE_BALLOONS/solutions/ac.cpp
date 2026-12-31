#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<ll> a(n + 2, 1);
    for (int i = 1; i <= n; i++) cin >> a[i];
    // best[l][r]: pop everything strictly between l and r
    vector<vector<ll>> best(n + 2, vector<ll>(n + 2));
    for (int size = 2; size <= n + 1; size++)
        for (int l = 0; l + size <= n + 1; l++) {
            int r = l + size;
            for (int last = l + 1; last < r; last++)
                best[l][r] = max(best[l][r], best[l][last] + a[l] * a[last] * a[r] + best[last][r]);
        }
    cout << best[0][n + 1] << "\n";
}
