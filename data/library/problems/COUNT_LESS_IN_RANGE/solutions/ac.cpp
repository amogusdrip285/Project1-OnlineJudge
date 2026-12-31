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
    vector<array<int, 4>> asked(q);
    for (int i = 0; i < q; i++) cin >> asked[i][1] >> asked[i][2] >> asked[i][0], asked[i][3] = i;
    sort(a.begin(), a.end());
    sort(asked.begin(), asked.end());
    vector<int> tree(n + 1), answer(q);
    auto up_to = [&](int i) {
        int sum = 0;
        for (; i > 0; i -= i & -i) sum += tree[i];
        return sum;
    };
    int used = 0;
    for (auto [x, l, r, id] : asked) {
        for (; used < n && a[used].first <= x; used++)
            for (int i = a[used].second; i <= n; i += i & -i) tree[i]++;
        answer[id] = up_to(r) - up_to(l - 1);
    }
    for (int x : answer) cout << x << "\n";
}
