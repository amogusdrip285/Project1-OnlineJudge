#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<pair<int, int>> points(n);
    vector<int> ys;
    for (auto& [x, y] : points) cin >> x >> y, ys.push_back(y);
    sort(points.begin(), points.end());
    sort(ys.begin(), ys.end());
    vector<array<int, 5>> events;
    for (int i = 0; i < q; i++) {
        int x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;
        events.push_back({x1 - 1, y1, y2, i, -1});
        events.push_back({x2, y1, y2, i, 1});
    }
    sort(events.begin(), events.end());
    vector<int> tree(n + 1), answer(q);
    auto below = [&](int y) {
        int sum = 0;
        for (int i = upper_bound(ys.begin(), ys.end(), y) - ys.begin(); i > 0; i -= i & -i) sum += tree[i];
        return sum;
    };
    size_t done = 0;
    for (auto [x, y1, y2, i, sign] : events) {
        for (; done < points.size() && points[done].first <= x; done++) {
            int j = lower_bound(ys.begin(), ys.end(), points[done].second) - ys.begin() + 1;
            for (; j <= n; j += j & -j) tree[j]++;
        }
        answer[i] += sign * (below(y2) - below(y1 - 1));
    }
    for (int x : answer) cout << x << "\n";
}
