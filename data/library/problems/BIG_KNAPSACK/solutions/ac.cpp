#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    int n;
    long long w;
    std::cin >> n >> w;
    std::vector<long long> lightest(100 * n + 1, 4e18);
    lightest[0] = 0;
    for (int i = 0; i < n; i++) {
        long long weight;
        int value;
        std::cin >> weight >> value;
        for (int total = 100 * n; total >= value; total--)
            lightest[total] = std::min(lightest[total], lightest[total - value] + weight);
    }
    int best = 100 * n;
    while (lightest[best] > w) best--;
    std::cout << best << "\n";
}
