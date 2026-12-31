#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<ll> a(n + 1), answer(q);
    for (int i = 1; i <= n; i++) cin >> a[i];
    const int LIMIT = 300;
    vector<vector<pair<int, int>>> small(LIMIT);
    for (int i = 0; i < q; i++) {
        int s, k;
        cin >> s >> k;
        if (k < LIMIT) small[k].push_back({s, i});
        else
            for (; s <= n; s += k) answer[i] += a[s];
    }
    for (int k = 1; k < LIMIT; k++) {
        if (small[k].empty()) continue;
        vector<ll> sum(a);
        for (int i = n - k; i > 0; i--) sum[i] += sum[i + k];
        for (auto [s, i] : small[k]) answer[i] = sum[s];
    }
    for (ll x : answer) cout << x << "\n";
}
