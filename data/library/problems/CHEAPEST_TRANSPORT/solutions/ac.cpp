#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Road {
    int to, room;
    ll price;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<Road> roads;
    vector<vector<int>> at(n + 1);
    while (m--) {
        int a, b, r, c;
        cin >> a >> b >> r >> c;
        at[a].push_back(roads.size()), roads.push_back({b, r, c});
        at[b].push_back(roads.size()), roads.push_back({a, 0, -c});
    }
    ll total = 0;
    while (k > 0) {
        vector<ll> dist(n + 1, LLONG_MAX);
        vector<int> by(n + 1, -1);
        vector<bool> waiting(n + 1);
        queue<int> todo;
        dist[1] = 0;
        todo.push(1);
        while (!todo.empty()) {
            int x = todo.front();
            todo.pop();
            waiting[x] = false;
            for (int id : at[x]) {
                auto [y, room, price] = roads[id];
                if (room == 0 || dist[x] + price >= dist[y]) continue;
                dist[y] = dist[x] + price;
                by[y] = id;
                if (!waiting[y]) waiting[y] = true, todo.push(y);
            }
        }
        if (dist[n] == LLONG_MAX) {
            cout << "-1\n";
            return 0;
        }
        int boxes = k;
        for (int x = n; x != 1; x = roads[by[x] ^ 1].to) boxes = min(boxes, roads[by[x]].room);
        for (int x = n; x != 1; x = roads[by[x] ^ 1].to) roads[by[x]].room -= boxes, roads[by[x] ^ 1].room += boxes;
        total += boxes * dist[n];
        k -= boxes;
    }
    cout << total << "\n";
}
