#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, int>>> next(n + 1);
    while (m--) {
        int a, b, c;
        cin >> a >> b >> c;
        next[a].push_back({b, c});
    }
    vector<int> tickets(n + 1, INT_MAX);
    deque<int> todo{1};
    tickets[1] = 0;
    while (!todo.empty()) {
        int x = todo.front();
        todo.pop_front();
        for (auto [y, c] : next[x]) {
            if (tickets[x] + c >= tickets[y]) continue;
            tickets[y] = tickets[x] + c;
            if (c == 0) todo.push_front(y);
            else todo.push_back(y);
        }
    }
    for (int i = 1; i <= n; i++) cout << (tickets[i] == INT_MAX ? -1 : tickets[i]) << " ";
    cout << "\n";
}
