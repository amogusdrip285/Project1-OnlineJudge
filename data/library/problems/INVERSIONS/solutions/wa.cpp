// Wrong: the answer does not fit in 32 bits.
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<int> a(n), sorted;
    for (int &x : a) std::cin >> x;
    sorted = a;
    std::sort(sorted.begin(), sorted.end());
    std::vector<int> tree(n + 1);
    unsigned total = 0;
    for (int seen = 0; seen < n; seen++) {
        int r = int(std::upper_bound(sorted.begin(), sorted.end(), a[seen]) - sorted.begin());
        total += seen;
        for (int i = r; i > 0; i &= i - 1) total -= tree[i];
        for (int i = r; i <= n; i += i & -i) tree[i]++;
    }
    std::cout << int(total) << "\n";
}
