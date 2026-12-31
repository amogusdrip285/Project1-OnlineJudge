#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    vector<vector<pair<int, int>>> next(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back({b, i});
        next[b].push_back({a, i});
    }
    vector<int> number(n + 1), low(n + 1), region(n + 1), waiting;
    vector<size_t> step(n + 1);
    int used = 0;
    for (int s = 1; s <= n; s++) {
        if (number[s]) continue;
        vector<pair<int, int>> stack{{s, -1}};
        number[s] = low[s] = ++used;
        waiting.push_back(s);
        while (!stack.empty()) {
            auto [x, road] = stack.back();
            if (step[x] < next[x].size()) {
                auto [y, id] = next[x][step[x]++];
                if (id == road) continue;
                if (number[y]) {
                    low[x] = min(low[x], number[y]);
                } else {
                    number[y] = low[y] = ++used;
                    waiting.push_back(y);
                    stack.push_back({y, id});
                }
                continue;
            }
            stack.pop_back();
            if (low[x] == number[x]) {  // everything since x is one region
                while (region[x] == 0) region[waiting.back()] = x, waiting.pop_back();
            }
            if (!stack.empty()) low[stack.back().first] = min(low[stack.back().first], low[x]);
        }
    }
    while (q--) {
        int a, b;
        cin >> a >> b;
        cout << (region[a] == region[b] ? "YES" : "NO") << "\n";
    }
}
