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
    vector<array<int, 3>> asked(q);
    for (auto& [l, r, k] : asked) cin >> l >> r >> k;
    vector<int> low(q, 1), high(q, n);  // how many of the sorted numbers must be added
    for (bool open = true; open;) {
        open = false;
        vector<vector<int>> check(n + 1);
        for (int i = 0; i < q; i++)
            if (low[i] < high[i]) check[(low[i] + high[i]) / 2].push_back(i), open = true;
        vector<int> tree(n + 1);
        auto count = [&](int i) {
            int sum = 0;
            for (; i > 0; i -= i & -i) sum += tree[i];
            return sum;
        };
        for (int added = 1; added <= n; added++) {
            for (int i = a[added - 1].second; i <= n; i += i & -i) tree[i]++;
            for (int i : check[added]) {
                auto [l, r, k] = asked[i];
                if (count(r) - count(l - 1) >= k) high[i] = added;
                else low[i] = added + 1;
            }
        }
    }
    for (int i = 0; i < q; i++) cout << a[low[i] - 1].first << "\n";
}
