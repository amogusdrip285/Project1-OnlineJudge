#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> next(n + 1);
    vector<pair<int, int>> roads(m);
    for (int i = 0; i < m; i++) {
        auto& [a, b] = roads[i];
        cin >> a >> b;
        next[a].push_back({b, i});
        next[b].push_back({a, i});
    }
    vector<int> number(n + 1), low(n + 1), region(n + 1), waiting{1}, degree(n + 1);
    vector<size_t> step(n + 1);
    vector<pair<int, int>> stack{{1, -1}};
    int used = number[1] = low[1] = 1;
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
        if (low[x] == number[x])
            while (region[x] == 0) region[waiting.back()] = x, waiting.pop_back();
        if (!stack.empty()) low[stack.back().first] = min(low[stack.back().first], low[x]);
    }
    for (auto [a, b] : roads)
        if (region[a] != region[b]) degree[region[a]]++, degree[region[b]]++;
    int leaves = count(degree.begin(), degree.end(), 1);
    cout << (leaves + 1) / 2 << "\n";
}
