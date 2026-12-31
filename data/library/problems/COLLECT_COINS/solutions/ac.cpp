#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<ll> coins(n + 1);
    for (int i = 1; i <= n; i++) cin >> coins[i];
    vector<vector<int>> next(n + 1), from(n + 1);
    while (m--) {
        int a, b;
        cin >> a >> b;
        next[a].push_back(b);
        from[b].push_back(a);
    }
    vector<int> finished, group(n + 1);
    vector<bool> seen(n + 1);
    for (int s = 1; s <= n; s++) {
        vector<int> todo{s};
        while (!todo.empty()) {
            int x = todo.back();
            todo.pop_back();
            if (x < 0) {
                finished.push_back(-x);
                continue;
            }
            if (seen[x]) continue;
            seen[x] = true;
            todo.push_back(-x);
            for (int y : next[x])
                if (!seen[y]) todo.push_back(y);
        }
    }
    // Groups come out in topological order, so the groups before one are complete.
    ll answer = 0;
    vector<ll> best(1);
    for (int i = n - 1; i >= 0; i--) {
        if (group[finished[i]]) continue;
        int id = best.size();
        ll own = 0, before = 0;
        vector<int> todo{finished[i]};
        group[finished[i]] = id;
        while (!todo.empty()) {
            int x = todo.back();
            todo.pop_back();
            own += coins[x];
            for (int y : from[x]) {
                if (!group[y]) group[y] = id, todo.push_back(y);
                else if (group[y] != id) before = max(before, best[group[y]]);
            }
        }
        best.push_back(own + before);
        answer = max(answer, own + before);
    }
    cout << answer << "\n";
}
