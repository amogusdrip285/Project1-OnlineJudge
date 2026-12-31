#include <algorithm>
#include <iostream>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    long long x, ending_here, best;
    std::cin >> n >> x;
    ending_here = best = x;
    while (--n) {
        std::cin >> x;
        ending_here = std::max(ending_here + x, x);
        best = std::max(best, ending_here);
    }
    std::cout << best << "\n";
}
