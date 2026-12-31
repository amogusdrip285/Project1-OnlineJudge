#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<vector<int>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<array<int, 21>> count(n + 1);
    vector<int> parent(n + 1), order{1};
    for (int i = 0; i < n; i++) {
        int x = order[i];
        count[x].fill(0);
        count[x][0] = 1;
        for (int y : next[x])
            if (y != parent[x]) parent[y] = x, order.push_back(y);
    }
    for (int i = n - 1; i > 0; i--)
        for (int d = 1; d <= k; d++) count[parent[order[i]]][d] += count[order[i]][d - 1];
    for (int i = 1; i < n; i++) {
        int x = order[i];
        // From far to near, because count[x][d - 2] must still be the value from below.
        for (int d = k; d >= 1; d--) count[x][d] += count[parent[x]][d - 1] - (d >= 2 ? count[x][d - 2] : 0);
    }
    for (int x = 1; x <= n; x++) cout << accumulate(count[x].begin(), count[x].begin() + k + 1, 0) << "\n";
}
