#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<ll> h(n), cost(n, LLONG_MAX);
    for (ll& x : h) cin >> x;
    cost[0] = 0;
    for (int i = 1; i < n; i++)
        for (int j = max(0, i - k); j < i; j++) cost[i] = min(cost[i], cost[j] + abs(h[i] - h[j]));
    cout << cost[n - 1] << "\n";
}
