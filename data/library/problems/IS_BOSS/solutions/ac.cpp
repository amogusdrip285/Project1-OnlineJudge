#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> children(n + 1);
    for (int i = 2; i <= n; i++) {
        int boss;
        cin >> boss;
        children[boss].push_back(i);
    }
    vector<int> in(n + 1), out(n + 1), todo{1};
    int time = 0;
    while (!todo.empty()) {
        int x = todo.back();
        todo.pop_back();
        if (x < 0) {
            out[-x] = time;
            continue;
        }
        in[x] = ++time;
        todo.push_back(-x);
        for (int y : children[x]) todo.push_back(y);
    }
    while (q--) {
        int a, b;
        cin >> a >> b;
        cout << (in[a] < in[b] && in[b] <= out[a] ? "YES" : "NO") << "\n";
    }
}
