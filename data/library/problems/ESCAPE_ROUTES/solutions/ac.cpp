#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Pipe {
    int to, room;
};

vector<Pipe> pipes;
vector<vector<int>> at;
vector<int> level;
vector<size_t> step;

void connect(int a, int b) {
    at[a].push_back(pipes.size()), pipes.push_back({b, 1});
    at[b].push_back(pipes.size()), pipes.push_back({a, 0});
}

bool push(int x, int goal) {
    if (x == goal) return true;
    for (; step[x] < at[x].size(); step[x]++) {
        int id = at[x][step[x]];
        auto [y, room] = pipes[id];
        if (room == 0 || level[y] != level[x] + 1 || !push(y, goal)) continue;
        pipes[id].room--, pipes[id ^ 1].room++;
        return true;
    }
    return false;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    int start = 2 * n * m, goal = start + 1, flow = 0;
    at.resize(goal + 1);
    auto cell = [&](int y, int x) { return 2 * (y * m + x); };
    for (int y = 0; y < n; y++)
        for (int x = 0; x < m; x++) {
            connect(cell(y, x), cell(y, x) + 1);
            if (y == 0 || x == 0 || y == n - 1 || x == m - 1) connect(cell(y, x) + 1, goal);
            if (y + 1 < n) connect(cell(y, x) + 1, cell(y + 1, x)), connect(cell(y + 1, x) + 1, cell(y, x));
            if (x + 1 < m) connect(cell(y, x) + 1, cell(y, x + 1)), connect(cell(y, x + 1) + 1, cell(y, x));
        }
    for (int i = 0; i < k; i++) {
        int y, x;
        cin >> y >> x;
        connect(start, cell(y - 1, x - 1));
    }
    while (true) {
        level.assign(goal + 1, -1);
        step.assign(goal + 1, 0);
        level[start] = 0;
        queue<int> todo;
        todo.push(start);
        while (!todo.empty()) {
            int x = todo.front();
            todo.pop();
            for (int id : at[x])
                if (pipes[id].room > 0 && level[pipes[id].to] == -1) level[pipes[id].to] = level[x] + 1, todo.push(pipes[id].to);
        }
        if (level[goal] == -1) break;
        while (push(start, goal)) flow++;
    }
    cout << (flow == k ? "YES" : "NO") << "\n";
}
