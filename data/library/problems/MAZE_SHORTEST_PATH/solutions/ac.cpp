#include <iostream>
#include <queue>
#include <string>
#include <vector>

int main() {
    int n, m;
    std::cin >> n >> m;
    std::string maze(m + 2, '#'), row;
    for (int i = 0; i < n; i++) {
        std::cin >> row;
        maze += "#" + row + "#";
    }
    maze += std::string(m + 2, '#');
    int start = (int)maze.find('S'), exit = (int)maze.find('E');
    std::vector<int> steps(maze.size(), -1);
    std::queue<int> queue;
    queue.push(start);
    steps[start] = 0;
    while (!queue.empty()) {
        int at = queue.front();
        queue.pop();
        for (int next : {at - 1, at + 1, at - m - 2, at + m + 2})
            if (maze[next] != '#' && steps[next] < 0) {
                steps[next] = steps[at] + 1;
                queue.push(next);
            }
    }
    std::cout << steps[exit] << "\n";
}
