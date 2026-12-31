#include <bits/stdc++.h>
using namespace std;
using ll = long long;

map<vector<int>, int> shapes;

int shape(int n) {
    vector<vector<int>> children(n + 1);
    for (int i = 2; i <= n; i++) {
        int parent;
        cin >> parent;
        children[parent].push_back(i);
    }
    vector<int> order{1}, number(n + 1);
    for (int i = 0; i < n; i++)
        for (int child : children[order[i]]) order.push_back(child);
    for (int i = n - 1; i >= 0; i--) {
        vector<int> key;
        for (int child : children[order[i]]) key.push_back(number[child]);
        sort(key.begin(), key.end());
        number[order[i]] = shapes.emplace(key, shapes.size()).first->second;
    }
    return number[1];
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        int first = shape(n), second = shape(n);
        cout << (first == second ? "YES" : "NO") << "\n";
    }
}
