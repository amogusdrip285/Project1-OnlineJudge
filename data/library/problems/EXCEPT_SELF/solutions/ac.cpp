#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    const ll MOD = 1000000006;
    int n;
    cin >> n;
    vector<ll> a(n), after(n + 1, 1);
    for (ll& x : a) cin >> x;
    for (int i = n - 1; i >= 0; i--) after[i] = after[i + 1] * a[i] % MOD;
    ll before = 1;
    for (int i = 0; i < n; i++) {
        cout << before * after[i + 1] % MOD << " ";
        before = before * a[i] % MOD;
    }
    cout << "\n";
}
