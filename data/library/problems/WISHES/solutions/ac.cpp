#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> next(2 * m), back(2 * m);
    while (n--) {
        char s, t;
        int a, b;
        cin >> s >> a >> t >> b;
        a = 2 * (a - 1) + (s == '-'), b = 2 * (b - 1) + (t == '-');
        for (auto [x, y] : {pair{a ^ 1, b}, {b ^ 1, a}}) next[x].push_back(y), back[y].push_back(x);
    }
    vector<int> order, group(2 * m, -1);
    vector<size_t> step(2 * m);
    vector<bool> seen(2 * m);
    for (int s = 0; s < 2 * m; s++) {
        if (seen[s]) continue;
        vector<int> stack{s};
        seen[s] = true;
        while (!stack.empty()) {
            int x = stack.back();
            if (step[x] == next[x].size()) {
                order.push_back(x);
                stack.pop_back();
            } else if (int y = next[x][step[x]++]; !seen[y]) {
                seen[y] = true;
                stack.push_back(y);
            }
        }
    }
    for (int i = 2 * m - 1; i >= 0; i--) {
        if (group[order[i]] != -1) continue;
        vector<int> stack{order[i]};
        group[order[i]] = i;
        while (!stack.empty()) {
            int x = stack.back();
            stack.pop_back();
            for (int y : back[x])
                if (group[y] == -1) group[y] = i, stack.push_back(y);
        }
    }
    bool possible = true;
    for (int x = 0; x < 2 * m; x += 2) possible &= group[x] != group[x + 1];
    cout << (possible ? "YES" : "NO") << "\n";
}
