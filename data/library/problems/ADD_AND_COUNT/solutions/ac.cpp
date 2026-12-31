#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int SIZE = 300;
    int n, q;
    cin >> n >> q;
    vector<ll> a(n), sorted(n), added(n / SIZE + 1);
    for (ll& x : a) cin >> x;
    auto refresh = [&](int block) {
        int from = block * SIZE, to = min(n, from + SIZE);
        copy(a.begin() + from, a.begin() + to, sorted.begin() + from);
        sort(sorted.begin() + from, sorted.begin() + to);
    };
    for (int block = 0; block * SIZE < n; block++) refresh(block);
    while (q--) {
        ll kind, l, r, x, count = 0;
        cin >> kind >> l >> r >> x;
        l--;
        for (int block = l / SIZE; block * SIZE < r; block++) {
            int from = max<ll>(l, block * SIZE), to = min<ll>(r, (block + 1) * SIZE);
            bool whole = to - from == SIZE;
            if (kind == 1 && whole) {
                added[block] += x;
            } else if (kind == 1) {
                for (int i = from; i < to; i++) a[i] += x;
                refresh(block);
            } else if (whole) {
                auto [low, high] = equal_range(sorted.begin() + from, sorted.begin() + to, x - added[block]);
                count += high - low;
            } else {
                for (int i = from; i < to; i++) count += a[i] + added[block] == x;
            }
        }
        if (kind == 2) cout << count << "\n";
    }
}
