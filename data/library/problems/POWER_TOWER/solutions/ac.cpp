#include <bits/stdc++.h>
using namespace std;
using ll = long long;

ll power(ll a, ll e, ll m) {
    ll result = 1;
    for (a %= m; e > 0; e /= 2) {
        if (e % 2 == 1) result = result * a % m;
        a = a * a % m;
    }
    return result;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const ll P = 1000000007;
    int t;
    cin >> t;
    while (t--) {
        ll a, b, c;
        cin >> a >> b >> c;
        if (a == 0) cout << (b == 0 && c > 0 ? 1 : 0) << "\n";
        else cout << power(a, power(b, c, P - 1), P) << "\n";
    }
}
