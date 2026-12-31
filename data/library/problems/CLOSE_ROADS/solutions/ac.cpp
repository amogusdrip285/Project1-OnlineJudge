#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> next(n + 1);  // (place, road side)
    vector<int> free(2 * m, 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back({b, 2 * i});
        next[b].push_back({a, 2 * i + 1});
    }
    for (int routes = 0;; routes++) {
        vector<int> by(n + 1, -1), from(n + 1);
        queue<int> todo{{1}};
        from[1] = 1;
        while (!todo.empty() && !from[n]) {
            int x = todo.front();
            todo.pop();
            for (auto [y, e] : next[x])
                if (free[e] && !from[y]) from[y] = x, by[y] = e, todo.push(y);
        }
        if (!from[n]) {
            cout << routes << "\n";
            return 0;
        }
        for (int x = n; x != 1; x = from[x]) free[by[x]]--, free[by[x] ^ 1]++;
    }
}
