#include <iostream>
#include <string>
#include <utility>
#include <vector>

int main() {
    int n, m;
    std::cin >> n >> m;
    std::vector<std::string> map(n);
    for (auto &row : map) std::cin >> row;
    int islands = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) {
            if (map[i][j] != '#') continue;
            islands++;
            std::vector<std::pair<int, int>> stack = {{i, j}};
            map[i][j] = '.';
            while (!stack.empty()) {
                auto [r, c] = stack.back();
                stack.pop_back();
                const int dr[] = {1, -1, 0, 0}, dc[] = {0, 0, 1, -1};
                for (int d = 0; d < 4; d++) {
                    int x = r + dr[d], y = c + dc[d];
                    if (x < 0 || y < 0 || x >= n || y >= m || map[x][y] != '#') continue;
                    map[x][y] = '.';
                    stack.push_back({x, y});
                }
            }
        }
    std::cout << islands << "\n";
}
