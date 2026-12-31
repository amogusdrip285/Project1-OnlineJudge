#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<array<ll, 3>> flights(m);
    for (auto& [a, b, w] : flights) cin >> a >> b >> w;
    vector<ll> dist(n + 1);
    bool changed = true;
    for (int round = 0; round < n && changed; round++) {
        changed = false;
        for (auto [a, b, w] : flights)
            if (dist[a] + w < dist[b]) dist[b] = max(dist[a] + w, -4000000000000000LL), changed = true;
    }
    cout << (changed ? "YES" : "NO") << "\n";
}
