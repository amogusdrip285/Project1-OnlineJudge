#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> next(n + 1);
    while (m--) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<int> found(n + 1), low(n + 1), used(n + 1), children(n + 1), path{1};
    vector<bool> key(n + 1);
    int time = 0;
    found[1] = low[1] = ++time;
    while (!path.empty()) {
        int x = path.back();
        if (used[x] < (int)next[x].size()) {
            int y = next[x][used[x]++];
            if (found[y]) {
                low[x] = min(low[x], found[y]);
                continue;
            }
            found[y] = low[y] = ++time;
            children[x]++;
            path.push_back(y);
            continue;
        }
        path.pop_back();
        if (path.empty()) break;
        int p = path.back();
        low[p] = min(low[p], low[x]);
        if (p != 1 && low[x] >= found[p]) key[p] = true;
    }
    key[1] = children[1] > 1;
    cout << count(key.begin(), key.end(), true) << "\n";
    for (int i = 1; i <= n; i++)
        if (key[i]) cout << i << " ";
    cout << "\n";
}
