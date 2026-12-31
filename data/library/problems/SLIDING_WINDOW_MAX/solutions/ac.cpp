#include <deque>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, k;
    std::cin >> n >> k;
    std::vector<int> a(n);
    std::deque<int> candidates;
    for (int i = 0; i < n; i++) {
        std::cin >> a[i];
        while (!candidates.empty() && a[candidates.back()] <= a[i]) candidates.pop_back();
        candidates.push_back(i);
        if (candidates.front() == i - k) candidates.pop_front();
        if (i >= k - 1) std::cout << a[candidates.front()] << (i + 1 < n ? " " : "\n");
    }
}
