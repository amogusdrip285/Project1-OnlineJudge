#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> a(n);
    for (string& row : a) cin >> row;
    const int DY[] = {0, 1, 0, -1}, DX[] = {1, 0, -1, 0};
    vector<int> turns(4 * n * m, INT_MAX);
    deque<int> todo;
    for (int i = 0; i < n * m; i++)
        if (a[i / m][i % m] == 'S')
            for (int d = 0; d < 4; d++) turns[4 * i + d] = 0, todo.push_back(4 * i + d);
    while (!todo.empty()) {
        int state = todo.front(), d = state % 4, y = state / 4 / m, x = state / 4 % m;
        todo.pop_front();
        if (a[y][x] == 'E') {
            cout << turns[state] << "\n";
            return 0;
        }
        for (int e = 0; e < 4; e++) {
            int next = state - d + e;
            if (turns[state] + 1 < turns[next]) turns[next] = turns[state] + 1, todo.push_back(next);
        }
        int v = y + DY[d], u = x + DX[d];
        if (v < 0 || u < 0 || v == n || u == m || a[v][u] == '#') continue;
        int next = 4 * (v * m + u) + d;
        if (turns[state] < turns[next]) turns[next] = turns[state], todo.push_front(next);
    }
    cout << "-1\n";
}
