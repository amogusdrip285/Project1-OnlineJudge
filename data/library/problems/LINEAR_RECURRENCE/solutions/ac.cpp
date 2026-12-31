#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll MOD = 1000000007;
using Matrix = vector<vector<ll>>;

Matrix times(const Matrix& a, const Matrix& b) {
    Matrix c(a.size(), vector<ll>(b[0].size()));
    for (size_t i = 0; i < a.size(); i++)
        for (size_t k = 0; k < b.size(); k++)
            for (size_t j = 0; j < b[0].size(); j++) c[i][j] = (c[i][j] + a[i][k] * b[k][j]) % MOD;
    return c;
}

int main() {
    ll k, n;
    cin >> k >> n;
    Matrix last(k, vector<ll>(1)), step(k, vector<ll>(k));
    for (int i = k - 1; i >= 0; i--) cin >> last[i][0];
    for (ll& c : step[0]) cin >> c;
    if (n <= k) {
        cout << last[k - n][0] % MOD << "\n";
        return 0;
    }
    for (int i = 1; i < k; i++) step[i][i - 1] = 1;
    for (n -= k; n > 0; n /= 2) {
        if (n % 2 == 1) last = times(step, last);
        step = times(step, step);
    }
    cout << last[0][0] << "\n";
}
