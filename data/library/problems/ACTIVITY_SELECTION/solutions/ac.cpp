#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<std::pair<int, int>> a(n);
    for (auto &[end, start] : a) std::cin >> start >> end;
    std::sort(a.begin(), a.end());
    int free_from = 0, count = 0;
    for (auto &[end, start] : a)
        if (start >= free_from) {
            count++;
            free_from = end;
        }
    std::cout << count << "\n";
}
