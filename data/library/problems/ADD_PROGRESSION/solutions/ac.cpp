#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    // step[i]: change of the slope at i; drop[i]: what disappears after a range
    vector<ll> step(n + 2), drop(n + 2);
    while (m--) {
        ll l, r, x;
        cin >> l >> r >> x;
        step[l] += x;
        step[r + 1] -= x;
        drop[r + 1] += (r - l + 1) * x;
    }
    ll slope = 0, value = 0;
    for (int i = 1; i <= n; i++) {
        slope += step[i];
        value += slope - drop[i];
        cout << value << " ";
    }
    cout << "\n";
}
