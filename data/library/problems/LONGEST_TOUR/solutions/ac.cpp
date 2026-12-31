#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m, T;
    cin >> n >> m >> T;
    vector<vector<pair<int, int>>> from(n + 1);
    while (m--) {
        int a, b, t;
        cin >> a >> b >> t;
        from[b].push_back({a, t});
    }
    const ll far = 1e18;
    vector<vector<ll>> time(n + 1, vector<ll>(n + 1, far));
    time[1][1] = 0;
    for (int b = 2; b <= n; b++)
        for (auto [a, t] : from[b])
            for (int k = 2; k <= b; k++) time[b][k] = min(time[b][k], time[a][k - 1] + t);
    int best = 0;
    for (int k = 1; k <= n; k++)
        if (time[n][k] <= T) best = k;
    cout << best << "\n";
}
