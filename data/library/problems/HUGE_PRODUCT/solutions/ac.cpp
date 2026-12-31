#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll MOD = 998244353;

ll power(ll a, ll e) {
    ll result = 1;
    for (; e > 0; e /= 2) {
        if (e % 2 == 1) result = result * a % MOD;
        a = a * a % MOD;
    }
    return result;
}

void transform(vector<ll>& a, bool back) {
    int n = a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n / 2;
        for (; j & bit; bit /= 2) j ^= bit;
        j ^= bit;
        if (i < j) swap(a[i], a[j]);
    }
    for (int size = 2; size <= n; size *= 2) {
        ll step = power(3, (MOD - 1) / size);
        if (back) step = power(step, MOD - 2);
        vector<ll> w(size / 2, 1);
        for (int i = 1; i < size / 2; i++) w[i] = w[i - 1] * step % MOD;
        for (int start = 0; start < n; start += size)
            for (int i = 0; i < size / 2; i++) {
                ll x = a[start + i], y = a[start + i + size / 2] * w[i] % MOD;
                a[start + i] = x + y < MOD ? x + y : x + y - MOD;
                a[start + i + size / 2] = x >= y ? x - y : x - y + MOD;
            }
    }
    if (!back) return;
    ll inverse = power(n, MOD - 2);
    for (ll& x : a) x = x * inverse % MOD;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s, t;
    cin >> s >> t;
    bool negative = false;
    for (string* x : {&s, &t})
        if ((*x)[0] == '-') negative = !negative, x->erase(0, 1);
    size_t size = 1;
    while (size < s.size() + t.size()) size *= 2;
    vector<ll> a(size), b(size);
    for (size_t i = 0; i < s.size(); i++) a[i] = s[s.size() - 1 - i] - '0';
    for (size_t i = 0; i < t.size(); i++) b[i] = t[t.size() - 1 - i] - '0';
    transform(a, false), transform(b, false);
    for (size_t i = 0; i < size; i++) a[i] = a[i] * b[i] % MOD;
    transform(a, true);
    string product;
    ll carry = 0;
    for (ll x : a) {
        carry += x;
        product += char('0' + carry % 10);
        carry /= 10;
    }
    while (product.size() > 1 && product.back() == '0') product.pop_back();
    if (negative && product != "0") product += '-';
    reverse(product.begin(), product.end());
    cout << product << "\n";
}
