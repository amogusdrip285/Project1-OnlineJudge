#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll P = 998244353;
ll power(ll a, ll b) {
    ll result = 1;
    for (; b > 0; b /= 2, a = a * a % P)
        if (b % 2) result = result * a % P;
    return result;
}
void ntt(vector<ll>& a, bool back) {
    int n = a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n / 2;
        for (; j & bit; bit /= 2) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    for (int size = 2; size <= n; size *= 2) {
        ll root = power(3, (P - 1) / size);
        if (back) root = power(root, P - 2);
        vector<ll> w(size / 2, 1);
        for (int i = 1; i < size / 2; i++) w[i] = w[i - 1] * root % P;
        for (int i = 0; i < n; i += size)
            for (int j = 0; j < size / 2; j++) {
                ll x = a[i + j], y = a[i + j + size / 2] * w[j] % P;
                a[i + j] = x + y < P ? x + y : x + y - P;
                a[i + j + size / 2] = x >= y ? x - y : x - y + P;
            }
    }
}
int main() {
    string s, t;
    cin >> s >> t;
    int n = s.size(), m = t.size(), size = 1;
    while (size < n + m) size *= 2;
    vector<ll> total(size);
    for (char c : {'a', 'b'}) {
        vector<ll> x(size), y(size);
        for (int i = 0; i < n; i++) x[i] = s[i] == c;
        for (int i = 0; i < m; i++) y[m - 1 - i] = t[i] == c;
        ntt(x, false);
        ntt(y, false);
        for (int i = 0; i < size; i++) total[i] = (total[i] + x[i] * y[i]) % P;
    }
    ntt(total, true);
    ll inverse = power(size, P - 2), best = -1;
    int where = 0;
    for (int i = 0; i + m <= n; i++) {
        ll count = total[i + m - 1] * inverse % P;
        if (count > best) best = count, where = i + 1;
    }
    cout << where << " " << best << "\n";
}
