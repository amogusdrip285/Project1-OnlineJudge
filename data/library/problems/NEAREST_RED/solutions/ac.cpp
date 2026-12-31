#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<vector<pair<int, int>>> above(n + 1);  // (centroid, distance)
    vector<bool> removed(n + 1);
    vector<int> size(n + 1), parent(n + 1), dist(n + 1), starts{1};
    auto walk = [&](int s) {
        vector<int> order{s};
        parent[s] = dist[s] = 0;
        for (size_t i = 0; i < order.size(); i++) {
            int x = order[i];
            size[x] = 1;
            for (int y : next[x])
                if (y != parent[x] && !removed[y]) parent[y] = x, dist[y] = dist[x] + 1, order.push_back(y);
        }
        return order;
    };
    while (!starts.empty()) {
        auto order = walk(starts.back());
        starts.pop_back();
        int total = order.size(), centre = 0;
        for (int i = total - 1; i >= 0; i--) {
            int x = order[i];
            if (2 * size[x] >= total) {
                centre = x;
                break;
            }
            size[parent[x]] += size[x];
        }
        for (int x : walk(centre)) above[x].push_back({centre, dist[x]});
        removed[centre] = true;
        for (int y : next[centre])
            if (!removed[y]) starts.push_back(y);
    }
    vector<int> best(n + 1, 1000000);
    auto paint = [&](int x) {
        for (auto [c, d] : above[x]) best[c] = min(best[c], d);
    };
    paint(1);
    while (q--) {
        int kind, x;
        cin >> kind >> x;
        if (kind == 1) {
            paint(x);
            continue;
        }
        int answer = INT_MAX;
        for (auto [c, d] : above[x]) answer = min(answer, best[c] + d);
        cout << answer << "\n";
    }
}
