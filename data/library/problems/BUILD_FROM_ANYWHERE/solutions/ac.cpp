#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const ll MOD = 1000000007;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<int>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<ll> inverse(n + 1, 1), ways(n + 1, 1);
    for (int i = 2; i <= n; i++) inverse[i] = (MOD - MOD / i) * inverse[MOD % i] % MOD;
    vector<int> parent(n + 1), size(n + 1, 1), order{1};
    for (int i = 0; i < n; i++)
        for (int y : next[order[i]])
            if (y != parent[order[i]]) parent[y] = order[i], order.push_back(y);
    for (int i = n - 1; i > 0; i--) size[parent[order[i]]] += size[order[i]];
    for (int x = 1; x <= n; x++) ways[1] = ways[1] * x % MOD * inverse[size[x]] % MOD;
    for (int i = 1; i < n; i++) {
        int x = order[i];
        ways[x] = ways[parent[x]] * size[x] % MOD * inverse[n - size[x]] % MOD;
    }
    for (int x = 1; x <= n; x++) cout << ways[x] << "\n";
}
