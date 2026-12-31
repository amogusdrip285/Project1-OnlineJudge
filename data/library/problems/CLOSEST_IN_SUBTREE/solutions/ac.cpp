#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> a(n + 1), parent(n + 1), order{1}, best(n + 1, INT_MAX);
    vector<vector<int>> below(n + 1);
    for (int i = 1; i <= n; i++) cin >> a[i];
    for (int i = 2; i <= n; i++) cin >> parent[i], below[parent[i]].push_back(i);
    for (int i = 0; i < n; i++)
        for (int y : below[order[i]]) order.push_back(y);
    vector<multiset<int>> numbers(n + 1);
    for (int i = n - 1; i >= 0; i--) {
        int x = order[i];
        auto& own = numbers[x];
        auto add = [&](int v) {
            auto it = own.insert(v);
            if (it != own.begin()) best[x] = min(best[x], v - *prev(it));
            if (next(it) != own.end()) best[x] = min(best[x], *next(it) - v);
        };
        for (int y : below[x]) {
            best[x] = min(best[x], best[y]);
            if (numbers[y].size() > own.size()) swap(numbers[y], own);
            for (int v : numbers[y]) add(v);
            numbers[y].clear();
        }
        add(a[x]);
    }
    for (int x = 1; x <= n; x++) cout << (best[x] == INT_MAX ? -1 : best[x]) << " ";
    cout << "\n";
}
