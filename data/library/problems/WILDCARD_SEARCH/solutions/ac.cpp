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
    string text, pattern;
    cin >> text >> pattern;
    int n = text.size(), m = pattern.size(), size = 1;
    while (size < n + m) size *= 2;
    // Random numbers for the letters, so that a sum of 0 modulo MOD by chance is very unlikely
    mt19937 random(20240609);
    vector<ll> code(128);
    for (char c = 'a'; c <= 'z'; c++) code[c] = random() % (MOD - 1) + 1;
    vector<ll> sum(size);
    for (int part = 1; part <= 3; part++) {  // p^3 t - 2 p^2 t^2 + p t^3
        vector<ll> a(size), b(size);
        for (int i = 0; i < n; i++) a[i] = power(code[text[i]], part);
        for (int i = 0; i < m; i++) b[m - 1 - i] = power(code[pattern[i]], 4 - part);
        transform(a, false), transform(b, false);
        for (int i = 0; i < size; i++) sum[i] = (sum[i] + a[i] * b[i] % MOD * (part == 2 ? MOD - 2 : 1)) % MOD;
    }
    transform(sum, true);
    vector<int> places;
    for (int i = 0; i + m <= n; i++)
        if (sum[i + m - 1] == 0) places.push_back(i + 1);
    cout << places.size() << "\n";
    for (int x : places) cout << x << " ";
    cout << "\n";
}
