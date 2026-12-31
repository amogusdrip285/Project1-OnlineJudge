#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    for (int& x : a) cin >> x;
    int block = max(1, int(n / sqrt(q)));
    vector<array<int, 3>> asked(q);
    for (int i = 0; i < q; i++) cin >> asked[i][0] >> asked[i][1], asked[i][0]--, asked[i][2] = i;
    sort(asked.begin(), asked.end(), [&](auto& x, auto& y) {
        int b = x[0] / block, c = y[0] / block;
        return b != c ? b < c : b % 2 ? x[1] > y[1] : x[1] < y[1];
    });
    vector<ll> count(100001), answer(q);
    ll power = 0;
    int l = 0, r = 0;
    auto add = [&](int x) { power += (2 * count[x]++ + 1) * x; };
    auto remove = [&](int x) { power -= (2 * --count[x] + 1) * x; };
    for (auto [from, to, i] : asked) {
        while (l > from) add(a[--l]);
        while (r < to) add(a[r++]);
        while (l < from) remove(a[l++]);
        while (r > to) remove(a[--r]);
        answer[i] = power;
    }
    for (ll x : answer) cout << x << "\n";
}
