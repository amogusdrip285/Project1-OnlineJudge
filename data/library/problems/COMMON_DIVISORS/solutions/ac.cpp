#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ll a, b;
    cin >> a >> b;
    ll g = __gcd(a, b);
    set<ll> divisors;
    for (ll d = 1; d * d <= g; d++)
        if (g % d == 0) divisors.insert(d), divisors.insert(g / d);
    cout << divisors.size() << "\n";
    for (ll d : divisors) cout << d << " ";
    cout << "\n";
}
