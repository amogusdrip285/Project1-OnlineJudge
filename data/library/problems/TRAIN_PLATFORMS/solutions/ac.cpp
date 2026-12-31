#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<int> arrive(n), leave(n);
    for (int i = 0; i < n; i++) std::cin >> arrive[i] >> leave[i];
    std::sort(arrive.begin(), arrive.end());
    std::sort(leave.begin(), leave.end());
    int gone = 0, best = 0;
    for (int i = 0; i < n; i++) {
        while (leave[gone] < arrive[i]) gone++;
        best = std::max(best, i + 1 - gone);
    }
    std::cout << best << "\n";
}
