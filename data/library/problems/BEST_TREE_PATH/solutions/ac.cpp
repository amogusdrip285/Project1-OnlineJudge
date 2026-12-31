#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> value(n + 1), down(n + 1);
    for (int i = 1; i <= n; i++) cin >> value[i];
    vector<vector<int>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<int> parent(n + 1), order{1};
    for (int i = 0; i < (int)order.size(); i++)
        for (int y : next[order[i]])
            if (y != parent[order[i]]) parent[y] = order[i], order.push_back(y);
    ll best = LLONG_MIN;
    for (int i = n - 1; i >= 0; i--) {
        int x = order[i];
        ll first = 0, second = 0;
        for (int y : next[x])
            if (y != parent[x]) {
                second = max(second, down[y]);
                if (second > first) swap(first, second);
            }
        best = max(best, value[x] + first + second);
        down[x] = value[x] + first;
    }
    cout << best << "\n";
}
