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
        int a, b;
        char colour;
        cin >> a >> b >> colour;
        next[a].push_back({b, colour == 'R'});
        next[b].push_back({a, colour == 'R'});
    }
    vector<array<int, 2>> coins(n + 1, {INT_MAX, INT_MAX});
    deque<pair<int, int>> todo{{1, 0}, {1, 1}};
    coins[1] = {0, 0};
    while (!todo.empty()) {
        auto [x, last] = todo.front();
        todo.pop_front();
        for (auto [y, colour] : next[x]) {
            int c = coins[x][last] + (colour != last);
            if (c >= coins[y][colour]) continue;
            coins[y][colour] = c;
            if (colour == last) todo.push_front({y, colour});
            else todo.push_back({y, colour});
        }
    }
    int best = min(coins[n][0], coins[n][1]);
    cout << (best == INT_MAX ? -1 : best) << "\n";
}
