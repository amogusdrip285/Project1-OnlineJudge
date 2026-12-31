#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> next(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        next[b].push_back(a);
    }
    vector<int> from(n + 1, -1);
    for (int s = 1; s <= n; s++) {
        if (from[s] >= 0) continue;
        from[s] = 0;
        vector<int> todo{s};
        while (!todo.empty()) {
            int x = todo.back();
            todo.pop_back();
            for (int y : next[x]) {
                if (y == from[x]) continue;
                if (from[y] >= 0) {
                    cout << "YES\n";
                    return 0;
                }
                from[y] = x;
                todo.push_back(y);
            }
        }
    }
    cout << "NO\n";
}
