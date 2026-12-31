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

vector<ll> times(vector<ll> a, vector<ll> b) {
    size_t length = a.size() + b.size() - 1, size = 1;
    if (min(a.size(), b.size()) <= 32) {
        vector<ll> c(length);
        for (size_t i = 0; i < a.size(); i++)
            for (size_t j = 0; j < b.size(); j++) c[i + j] = (c[i + j] + a[i] * b[j]) % MOD;
        return c;
    }
    while (size < length) size *= 2;
    a.resize(size), b.resize(size);
    transform(a, false), transform(b, false);
    for (size_t i = 0; i < size; i++) a[i] = a[i] * b[i] % MOD;
    transform(a, true);
    a.resize(length);
    return a;
}

vector<ll> numbers;

vector<ll> product(int from, int to) {
    if (to - from == 1) return {1, numbers[from] % MOD};
    int middle = (from + to) / 2;
    return times(product(from, middle), product(middle, to));
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    numbers.resize(n);
    for (ll& x : numbers) cin >> x;
    cout << product(0, n)[k] << "\n";
}
