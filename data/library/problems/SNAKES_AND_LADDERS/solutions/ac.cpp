#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<int> jump(n + 1), dist(n + 1, -1);
    iota(jump.begin(), jump.end(), 0);
    while (k--) {
        int a, b;
        cin >> a >> b;
        jump[a] = b;
    }
    queue<int> todo;
    todo.push(1);
    dist[1] = 0;
    while (!todo.empty()) {
        int x = todo.front();
        todo.pop();
        for (int y = x + 1; y <= min(n, x + 6); y++)
            if (dist[jump[y]] == -1) dist[jump[y]] = dist[x] + 1, todo.push(jump[y]);
    }
    cout << dist[n] << "\n";
}
