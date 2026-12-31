#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll a, b;
    cin >> a >> b;
    vector<bool> small(1000001, true), prime(b - a + 1, true);
    if (a == 1) prime[0] = false;
    for (ll p = 2; p * p <= b; p++) {
        if (!small[p]) continue;
        for (ll x = p * p; x <= 1000000; x += p) small[x] = false;
        for (ll x = max(p * p, (a + p - 1) / p * p); x <= b; x += p) prime[x - a] = false;
    }
    cout << count(prime.begin(), prime.end(), true) << "\n";
}
