#include <iostream>
#include <queue>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    std::cin >> n >> m;
    std::vector<std::vector<int>> near(n + 1);
    while (m--) {
        int a, b;
        std::cin >> a >> b;
        near[a].push_back(b);
        near[b].push_back(a);
    }
    std::vector<int> team(n + 1, -1);
    for (int s = 1; s <= n; s++) {
        if (team[s] >= 0) continue;
        team[s] = 0;
        std::queue<int> queue;
        queue.push(s);
        while (!queue.empty()) {
            int a = queue.front();
            queue.pop();
            for (int b : near[a]) {
                if (team[b] < 0) {
                    team[b] = 1 - team[a];
                    queue.push(b);
                } else if (team[b] == team[a]) {
                    std::cout << "NO\n";
                    return 0;
                }
            }
        }
    }
    std::cout << "YES\n";
}
