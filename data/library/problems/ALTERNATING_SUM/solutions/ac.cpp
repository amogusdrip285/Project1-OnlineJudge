#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<ll> a(n + 1), tree(n + 1);
    auto add = [&](int i, ll x) {
        for (; i <= n; i += i & -i) tree[i] += x;
    };
    auto up_to = [&](int i) {
        ll sum = 0;
        for (; i > 0; i -= i & -i) sum += tree[i];
        return sum;
    };
    auto sign = [](int i) { return i % 2 == 1 ? 1 : -1; };
    for (int i = 1; i <= n; i++) cin >> a[i], add(i, sign(i) * a[i]);
    while (q--) {
        ll kind, x, y;
        cin >> kind >> x >> y;
        if (kind == 1) add(x, sign(x) * (y - a[x])), a[x] = y;
        else cout << sign(x) * (up_to(y) - up_to(x - 1)) << "\n";
    }
}
