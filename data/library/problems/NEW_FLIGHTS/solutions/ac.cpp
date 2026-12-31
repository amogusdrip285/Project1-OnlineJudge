#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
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
    int groups = 0;
    for (int i = n - 1; i >= 0; i--) {
        if (group[finished[i]]) continue;
        vector<int> todo{finished[i]};
        group[finished[i]] = ++groups;
        while (!todo.empty()) {
            int x = todo.back();
            todo.pop_back();
            for (int y : from[x])
                if (!group[y]) group[y] = groups, todo.push_back(y);
        }
    }
    vector<bool> entered(groups + 1), left(groups + 1);
    for (int x = 1; x <= n; x++)
        for (int y : next[x])
            if (group[x] != group[y]) left[group[x]] = entered[group[y]] = true;
    int sources = groups - count(entered.begin(), entered.end(), true);
    int sinks = groups - count(left.begin(), left.end(), true);
    cout << (groups == 1 ? 0 : max(sources, sinks)) << "\n";
}
