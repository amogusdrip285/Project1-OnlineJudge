#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<pair<int, int>> a(n);
    for (int i = 0; i < n; i++) cin >> a[i].first, a[i].second = i + 1;
    sort(a.begin(), a.end());
    vector<array<int, 4>> asked(q);
    for (int i = 0; i < q; i++) {
        int l, r, x;
        cin >> l >> r >> x;
        asked[i] = {x, l, r, i};
    }
    sort(asked.begin(), asked.end());
    vector<int> tree(n + 1), answer(q);
    auto count = [&](int i) {
        int sum = 0;
        for (; i > 0; i -= i & -i) sum += tree[i];
        return sum;
    };
    int done = 0;
    for (auto [x, l, r, i] : asked) {
        for (; done < n && a[done].first <= x; done++)
            for (int j = a[done].second; j <= n; j += j & -j) tree[j]++;
        answer[i] = count(r) - count(l - 1);
    }
    for (int x : answer) cout << x << "\n";
}
