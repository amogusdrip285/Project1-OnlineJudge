#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Block {
    ll sum = 0, first = 0, last = 0, best = 0;
};
Block join(const Block& a, const Block& b) {
    return {a.sum + b.sum, max(a.first, a.sum + b.first), max(b.last, b.sum + a.last),
            max({a.best, b.best, a.last + b.first})};
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q, size = 1;
    cin >> n >> q;
    while (size < n) size *= 2;
    vector<Block> tree(2 * size);
    auto leaf = [](ll x) { return Block{x, max(x, 0LL), max(x, 0LL), max(x, 0LL)}; };
    for (int i = 0; i < n; i++) {
        ll x;
        cin >> x;
        tree[size + i] = leaf(x);
    }
    for (int i = size - 1; i > 0; i--) tree[i] = join(tree[2 * i], tree[2 * i + 1]);
    while (q--) {
        ll i, x;
        cin >> i >> x;
        i += size - 1;
        tree[i] = leaf(x);
        while (i /= 2) tree[i] = join(tree[2 * i], tree[2 * i + 1]);
        cout << tree[1].best << "\n";
    }
}
