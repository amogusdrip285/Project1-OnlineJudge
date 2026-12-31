#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ll t, p;
    cin >> t >> p;
    while (t--) {
        ll a, b;
        cin >> a >> b;
        for (ll e = p - 2; e > 0; e /= 2) {
            if (e % 2 == 1) a = a * b % p;
            b = b * b % p;
        }
        cout << a % p << "\n";
    }
}
