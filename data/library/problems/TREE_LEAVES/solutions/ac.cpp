#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<int>> children(n + 1);
    for (int i = 2; i <= n; i++) {
        int parent;
        cin >> parent;
        children[parent].push_back(i);
    }
    int leaves = 0, height = 0;
    queue<pair<int, int>> todo;
    todo.push({1, 0});
    while (!todo.empty()) {
        auto [x, depth] = todo.front();
        todo.pop();
        height = max(height, depth);
        leaves += children[x].empty();
        for (int child : children[x]) todo.push({child, depth + 1});
    }
    cout << leaves << " " << height << "\n";
}
