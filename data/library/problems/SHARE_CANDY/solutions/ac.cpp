#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll P = 1000000007;
ll power(ll a, ll b) {
    ll result = 1;
    for (; b > 0; b /= 2, a = a * a % P)
        if (b % 2) result = result * a % P;
    return result;
}
int main() {
    vector<ll> f(2000001, 1);
    for (size_t i = 1; i < f.size(); i++) f[i] = f[i - 1] * i % P;
    int t;
    cin >> t;
    while (t--) {
        ll n, k, m;
        cin >> n >> k >> m;
        n -= k * m;
        cout << (n < 0 ? 0 : f[n + k - 1] * power(f[n] * f[k - 1] % P, P - 2) % P) << "\n";
    }
}
