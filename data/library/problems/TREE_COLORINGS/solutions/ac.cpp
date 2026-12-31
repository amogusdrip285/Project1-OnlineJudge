#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const ll MOD = 1000000007;
    int n;
    cin >> n;
    vector<vector<int>> next(n + 1);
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
    vector<ll> white(n + 1, 1), black(n + 1, 1);
    for (int i = n - 1; i > 0; i--) {
        int x = order[i], p = parent[x];
        white[p] = white[p] * (white[x] + black[x]) % MOD;
        black[p] = black[p] * white[x] % MOD;
    }
    cout << (white[1] + black[1]) % MOD << "\n";
}
