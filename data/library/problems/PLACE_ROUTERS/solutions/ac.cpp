#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, k;
    std::cin >> n >> k;
    std::vector<int> x(n);
    for (int &p : x) std::cin >> p;
    std::sort(x.begin(), x.end());
    int low = 0, high = x.back() - x.front();
    while (low < high) {
        int d = low + (high - low + 1) / 2;
        int routers = 1, last = x[0];
        for (int p : x)
            if (p - last >= d) {
                routers++;
                last = p;
            }
        if (routers >= k) low = d;
        else high = d - 1;
    }
    std::cout << low << "\n";
}
