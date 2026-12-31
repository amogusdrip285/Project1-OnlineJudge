#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll m;
    cin >> n >> m;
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
    // down[x]: ways below x with x black; up[x]: the same for its parent without x, plus "white".
    vector<ll> down(n + 1, 1 % m), up(n + 1, 1 % m);
    for (int i = n - 1; i > 0; i--) down[parent[order[i]]] = down[parent[order[i]]] * (down[order[i]] + 1) % m;
    for (int x : order) {
        vector<int> children;
        for (int y : next[x])
            if (y != parent[x]) children.push_back(y);
        ll before = up[x];
        for (int y : children) {
            up[y] = before;
            before = before * (down[y] + 1) % m;
        }
        ll after = 1;
        for (int i = (int)children.size() - 1; i >= 0; i--) {
            int y = children[i];
            up[y] = (up[y] * after + 1) % m;
            after = after * (down[y] + 1) % m;
        }
    }
    for (int i = 1; i <= n; i++) cout << down[i] * up[i] % m << "\n";
}
