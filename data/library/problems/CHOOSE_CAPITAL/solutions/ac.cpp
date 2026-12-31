#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<pair<int, int>>> next(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        next[a].push_back({b, 0});
        next[b].push_back({a, 1});
    }
    // turn[x]: compared with capital 1, how many more roads must be turned for capital x
    vector<int> turn(n + 1), parent(n + 1), order{1};
    int first = 0;
    for (int i = 0; i < n; i++) {
        int x = order[i];
        for (auto [y, wrong] : next[x]) {
            if (y == parent[x]) continue;
            parent[y] = x;
            first += wrong;
            turn[y] = turn[x] + (wrong ? -1 : 1);
            order.push_back(y);
        }
    }
    int best = *min_element(turn.begin() + 1, turn.end());
    cout << first + best << "\n";
    for (int x = 1; x <= n; x++)
        if (turn[x] == best) cout << x << " ";
    cout << "\n";
}
