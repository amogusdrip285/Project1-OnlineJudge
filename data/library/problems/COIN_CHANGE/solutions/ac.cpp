#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    int n, s;
    std::cin >> n >> s;
    const int NEVER = 1000000000;
    std::vector<int> best(s + 1, NEVER);
    best[0] = 0;
    while (n--) {
        int coin;
        std::cin >> coin;
        for (int sum = coin; sum <= s; sum++) best[sum] = std::min(best[sum], best[sum - coin] + 1);
    }
    std::cout << (best[s] >= NEVER ? -1 : best[s]) << "\n";
}
