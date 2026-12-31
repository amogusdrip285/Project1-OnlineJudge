#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, most = 0;
    cin >> n;
    vector<int> parent(n + 1), order{1}, count;
    vector<vector<int>> below(n + 1), shapes(n + 1);
    for (int i = 2; i <= n; i++) cin >> parent[i], below[parent[i]].push_back(i);
    for (int i = 0; i < n; i++)
        for (int y : below[order[i]]) order.push_back(y);
    map<vector<int>, int> number;
    for (int i = n - 1; i >= 0; i--) {
        int x = order[i];
        sort(shapes[x].begin(), shapes[x].end());
        int id = number.emplace(shapes[x], number.size()).first->second;
        if (id == (int)count.size()) count.push_back(0);
        most = max(most, ++count[id]);
        shapes[parent[x]].push_back(id);
    }
    cout << count.size() << " " << most << "\n";
}
