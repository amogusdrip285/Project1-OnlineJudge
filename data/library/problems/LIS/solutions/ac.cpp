#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<int> smallest_end;
    while (n--) {
        int x;
        std::cin >> x;
        auto it = std::lower_bound(smallest_end.begin(), smallest_end.end(), x);
        if (it == smallest_end.end()) smallest_end.push_back(x);
        else *it = x;
    }
    std::cout << smallest_end.size() << "\n";
}
