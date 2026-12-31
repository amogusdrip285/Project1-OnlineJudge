#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct Pipe {
    int to, room;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> points(n);
    vector<vector<int>> plays(n, vector<int>(n));
    for (int& p : points) cin >> p;
    for (auto& row : plays)
        for (int& x : row) cin >> x;
    for (int team = 0; team < n; team++) {
        int most = points[team] + accumulate(plays[team].begin(), plays[team].end(), 0);
        bool possible = *max_element(points.begin(), points.end()) <= most;
        // Nodes: teams, then pairs of teams, then start and goal
        int start = n + n * n, goal = start + 1, open = 0;
        vector<Pipe> pipes;
        vector<vector<int>> at(goal + 1);
        auto connect = [&](int a, int b, int room) {
            at[a].push_back(pipes.size()), pipes.push_back({b, room});
            at[b].push_back(pipes.size()), pipes.push_back({a, 0});
        };
        for (int i = 0; i < n && possible; i++) {
            if (i != team) connect(i, goal, most - points[i]);
            for (int j = 0; j < i; j++) {
                if (i == team || j == team || plays[i][j] == 0) continue;
                open += plays[i][j];
                connect(start, n + i * n + j, plays[i][j]);
                connect(n + i * n + j, i, plays[i][j]);
                connect(n + i * n + j, j, plays[i][j]);
            }
        }
        while (possible && open > 0) {
            vector<int> by(goal + 1, -1);
            queue<int> todo;
            todo.push(start);
            while (!todo.empty() && by[goal] == -1) {
                int x = todo.front();
                todo.pop();
                for (int id : at[x]) {
                    int y = pipes[id].to;
                    if (pipes[id].room > 0 && by[y] == -1 && y != start) by[y] = id, todo.push(y);
                }
            }
            if (by[goal] == -1) break;
            int flow = open;
            for (int x = goal; x != start; x = pipes[by[x] ^ 1].to) flow = min(flow, pipes[by[x]].room);
            for (int x = goal; x != start; x = pipes[by[x] ^ 1].to) pipes[by[x]].room -= flow, pipes[by[x] ^ 1].room += flow;
            open -= flow;
        }
        cout << (possible && open == 0 ? "YES" : "NO") << "\n";
    }
}
