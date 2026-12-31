#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll MOD = 1000000007;
vector<ll> a;

ll solve(int from, int to) {  // all ranges inside [from, to)
    if (to - from == 1) return a[from] * a[from] % MOD;
    int middle = (from + to) / 2, size = to - middle;
    ll sum = solve(from, middle) + solve(middle, to);
    // Prefix sums over the right half: of the maxima, the minima and their products
    vector<ll> high(size + 1), low(size + 1), both(size + 1);
    ll big = a[middle], small = a[middle];
    for (int i = 0; i < size; i++) {
        big = max(big, a[middle + i]), small = min(small, a[middle + i]);
        high[i + 1] = (high[i] + big) % MOD;
        low[i + 1] = (low[i] + small) % MOD;
        both[i + 1] = (both[i] + big * small) % MOD;
    }
    big = small = a[middle - 1];
    int p = 0, q = 0;  // so many right ends don't change the maximum / the minimum
    for (int l = middle - 1; l >= from; l--) {
        big = max(big, a[l]), small = min(small, a[l]);
        while (p < size && a[middle + p] <= big) p++;
        while (q < size && a[middle + q] >= small) q++;
        sum += big * small % MOD * min(p, q) % MOD;
        if (p < q) sum += (high[q] - high[p] + MOD) * small % MOD;
        else sum += (low[p] - low[q] + MOD) * big % MOD;
        sum += both[size] - both[max(p, q)] + MOD;
    }
    return sum % MOD;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    a.resize(n);
    for (ll& x : a) cin >> x;
    cout << solve(0, n) << "\n";
}
