#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n;
    cin >> n;
    vector<vector<ll>> fit(n, vector<ll>(n));
    for (auto& row : fit)
        for (ll& x : row) cin >> x;
    vector<ll> best(1 << n, -1);
    best[0] = 0;
    for (int paired = 0; paired < 1 << n; paired++) {
        if (best[paired] < 0) continue;
        int i = 0;
        while (paired >> i & 1) i++;
        for (int j = i + 1; j < n; j++) {
            if (paired >> j & 1) continue;
            ll& after = best[paired | 1 << i | 1 << j];
            after = max(after, best[paired] + fit[i][j]);
        }
    }
    cout << best.back() << "\n";
}
