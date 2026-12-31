#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> best(n + 1);
    vector<vector<int>> next(n + 1);
    for (int i = 1; i <= n; i++) cin >> best[i];
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<int> parent(n + 1), order{1};
    for (int i = 0; i < n; i++)
        for (int y : next[order[i]])
            if (y != parent[order[i]]) parent[y] = order[i], order.push_back(y);
    for (int i = n - 1; i > 0; i--) best[parent[order[i]]] += max(0LL, best[order[i]]);
    cout << *max_element(best.begin() + 1, best.end()) << "\n";
}
