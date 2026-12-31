#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    // At the same x: streets begin, then the vertical ones are counted, then streets end.
    vector<array<int, 4>> events;
    while (n--) {
        int x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;
        if (y1 == y2) {
            events.push_back({x1, 0, y1, 0});
            events.push_back({x2, 2, y1, 0});
        } else {
            events.push_back({x1, 1, y1, y2});
        }
    }
    sort(events.begin(), events.end());
    const int N = 1000001;
    vector<int> tree(N + 1);
    auto add = [&](int y, int change) {
        for (int i = y + 1; i <= N; i += i & -i) tree[i] += change;
    };
    auto below = [&](int y) {
        int sum = 0;
        for (int i = y + 1; i > 0; i -= i & -i) sum += tree[i];
        return sum;
    };
    ll crossings = 0;
    for (auto [x, kind, a, b] : events) {
        if (kind == 0) add(a, 1);
        else if (kind == 2) add(a, -1);
        else crossings += below(b) - below(a - 1);
    }
    cout << crossings << "\n";
}
