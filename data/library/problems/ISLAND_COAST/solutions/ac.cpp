#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m, longest = 0;
    cin >> n >> m;
    vector<string> a(n + 2, string(m + 2, '.'));
    for (int y = 1; y <= n; y++) {
        cin >> a[y];
        a[y] = "." + a[y] + ".";
    }
    for (int y = 1; y <= n; y++)
        for (int x = 1; x <= m; x++) {
            if (a[y][x] != '#') continue;
            int coast = 0;
            queue<pair<int, int>> todo;
            todo.push({y, x});
            a[y][x] = 'v';
            while (!todo.empty()) {
                auto [v, u] = todo.front();
                todo.pop();
                for (auto [dy, dx] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                    char& next = a[v + dy][u + dx];
                    if (next == '.') coast++;
                    if (next == '#') next = 'v', todo.push({v + dy, u + dx});
                }
            }
            longest = max(longest, coast);
        }
    cout << longest << "\n";
}
