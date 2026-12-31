#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<array<int, 3>> a(n);
    vector<int> ends(n), inside(n), outside(n), tree(n + 1);
    for (int i = 0; i < n; i++) {
        int l, r;
        cin >> l >> r;
        a[i] = {l, -r, i};
        ends[i] = r;
    }
    sort(a.begin(), a.end());
    sort(ends.begin(), ends.end());
    auto rank = [&](int r) { return int(lower_bound(ends.begin(), ends.end(), r) - ends.begin()) + 1; };
    auto add = [&](int i) {
        for (; i <= n; i += i & -i) tree[i]++;
    };
    auto up_to = [&](int i) {
        int sum = 0;
        for (; i > 0; i -= i & -i) sum += tree[i];
        return sum;
    };
    for (int k = 0; k < n; k++) {
        int r = rank(-a[k][1]);
        outside[a[k][2]] = k - up_to(r - 1);
        add(r);
    }
    fill(tree.begin(), tree.end(), 0);
    for (int k = n - 1; k >= 0; k--) {
        int r = rank(-a[k][1]);
        inside[a[k][2]] = up_to(r);
        add(r);
    }
    for (int x : inside) cout << x << " ";
    cout << "\n";
    for (int x : outside) cout << x << " ";
    cout << "\n";
}
