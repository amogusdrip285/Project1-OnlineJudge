#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<int> most, added;

void add(int node, int low, int high, int l, int r, int x) {  // half-open ranges
    if (r <= low || high <= l) return;
    if (l <= low && high <= r) {
        most[node] += x, added[node] += x;
        return;
    }
    int middle = (low + high) / 2;
    add(2 * node, low, middle, l, r, x);
    add(2 * node + 1, middle, high, l, r, x);
    most[node] = max(most[2 * node], most[2 * node + 1]) + added[node];
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, best = 0;
    cin >> n;
    vector<array<int, 4>> events;
    vector<int> ys;
    while (n--) {
        int x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;
        events.push_back({x1, 1, y1, y2});
        events.push_back({x2, -1, y1, y2});
        ys.push_back(y1), ys.push_back(y2);
    }
    sort(events.begin(), events.end());
    sort(ys.begin(), ys.end());
    ys.erase(unique(ys.begin(), ys.end()), ys.end());
    int size = ys.size();
    most.resize(4 * size), added.resize(4 * size);
    auto place = [&](int y) { return lower_bound(ys.begin(), ys.end(), y) - ys.begin(); };
    for (auto [x, change, y1, y2] : events) {
        add(1, 0, size, place(y1), place(y2), change);
        best = max(best, most[1]);
    }
    cout << best << "\n";
}
