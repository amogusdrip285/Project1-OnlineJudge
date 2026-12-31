#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<int> boss(n + 1), size(n + 1), order = {1};
    std::vector<std::vector<int>> team(n + 1);
    for (int i = 2; i <= n; i++) {
        std::cin >> boss[i];
        team[boss[i]].push_back(i);
    }
    for (int i = 0; i < (int)order.size(); i++)
        for (int person : team[order[i]]) order.push_back(person);
    for (int i = n - 1; i > 0; i--) size[boss[order[i]]] += size[order[i]] + 1;
    for (int i = 1; i <= n; i++) std::cout << size[i] << (i < n ? " " : "\n");
}
