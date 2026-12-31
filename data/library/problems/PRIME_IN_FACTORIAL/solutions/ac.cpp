#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll n, m, best = LLONG_MAX;
    cin >> n >> m;
    auto check = [&](ll p, int power) {
        ll count = 0;
        for (ll rest = n / p; rest > 0; rest /= p) count += rest;
        best = min(best, count / power);
    };
    for (ll p = 2; p * p <= m; p++) {
        int power = 0;
        while (m % p == 0) m /= p, power++;
        if (power > 0) check(p, power);
    }
    if (m > 1) check(m, 1);
    cout << best << "\n";
}
