#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<int> p(n);
    for (int &x : p) std::cin >> x;
    std::next_permutation(p.begin(), p.end());
    for (int i = 0; i < n; i++) std::cout << p[i] << (i + 1 < n ? " " : "\n");
}
