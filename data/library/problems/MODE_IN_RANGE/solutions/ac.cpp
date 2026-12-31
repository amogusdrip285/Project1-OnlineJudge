#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> a(n), values;
    for (int& x : a) cin >> x;
    values = a;
    sort(values.begin(), values.end());
    for (int& x : a) x = lower_bound(values.begin(), values.end(), x) - values.begin();
    const int SIZE = max(1, int(n / sqrt(q)));
    vector<array<int, 3>> asked(q);
    for (int i = 0; i < q; i++) cin >> asked[i][0] >> asked[i][1], asked[i][0]--, asked[i][2] = i;
    sort(asked.begin(), asked.end(), [&](auto& x, auto& y) {
        int a = x[0] / SIZE, b = y[0] / SIZE;
        return a != b ? a < b : a % 2 ? x[1] > y[1] : x[1] < y[1];
    });
    vector<int> count(n), with(n + 1), answer(q);
    int most = 0, l = 0, r = 0;
    auto add = [&](int x) {
        with[count[x]]--;
        with[++count[x]]++;
        most = max(most, count[x]);
    };
    auto take = [&](int x) {
        if (--with[count[x]] == 0 && most == count[x]) most--;
        with[--count[x]]++;
    };
    for (auto [from, to, id] : asked) {
        while (l > from) add(a[--l]);
        while (r < to) add(a[r++]);
        while (l < from) take(a[l++]);
        while (r > to) take(a[--r]);
        answer[id] = most;
    }
    for (int x : answer) cout << x << "\n";
}
