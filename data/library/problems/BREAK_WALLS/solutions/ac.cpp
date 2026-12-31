#include <deque>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

int main() {
    int n, m;
    std::cin >> n >> m;
    std::vector<std::string> maze(n);
    for (auto &row : maze) std::cin >> row;
    std::vector<std::vector<int>> broken(n, std::vector<int>(m, 1000000000));
    std::deque<std::pair<int, int>> queue = {{0, 0}};
    broken[0][0] = 0;
    while (!queue.empty()) {
        auto [r, c] = queue.front();
        queue.pop_front();
        const int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
        for (int d = 0; d < 4; d++) {
            int x = r + dr[d], y = c + dc[d];
            if (x < 0 || y < 0 || x >= n || y >= m) continue;
            int cost = maze[x][y] == '#';
            if (broken[r][c] + cost >= broken[x][y]) continue;
            broken[x][y] = broken[r][c] + cost;
            if (cost) queue.push_back({x, y});
            else queue.push_front({x, y});
        }
    }
    std::cout << broken[n - 1][m - 1] << "\n";
}
