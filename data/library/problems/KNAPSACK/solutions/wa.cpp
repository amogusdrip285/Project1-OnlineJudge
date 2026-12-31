// Wrong: going up lets an item be used several times.
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    int n, w;
    std::cin >> n >> w;
    std::vector<long long> best(w + 1);
    while (n--) {
        long long weight, value;
        std::cin >> weight >> value;
        for (long long total = weight; total <= w; total++)
            best[total] = std::max(best[total], best[total - weight] + value);
    }
    std::cout << best[w] << "\n";
}
