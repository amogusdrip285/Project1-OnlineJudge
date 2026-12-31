#include <algorithm>
#include <iostream>
#include <vector>

std::vector<long long> prefix, before, now;

// The best last cut only moves to the right, so half of the options fall away at each split.
void solve(int left, int right, int from, int to) {
    if (left > right) return;
    int middle = (left + right) / 2, cut = from;
    now[middle] = 4e18;
    for (int i = from; i <= std::min(to, middle - 1); i++) {
        if (before[i] >= (long long)4e18) continue;
        long long sum = prefix[middle] - prefix[i];
        if (before[i] + sum * sum < now[middle]) {
            now[middle] = before[i] + sum * sum;
            cut = i;
        }
    }
    solve(left, middle - 1, from, cut);
    solve(middle + 1, right, cut, to);
}

int main() {
    int n, k;
    std::cin >> n >> k;
    prefix.resize(n + 1);
    for (int i = 1; i <= n; i++) {
        std::cin >> prefix[i];
        prefix[i] += prefix[i - 1];
    }
    now.assign(n + 1, 4e18);
    now[0] = 0;
    for (int blocks = 1; blocks <= k; blocks++) {
        before = now;
        now[0] = 4e18;
        solve(blocks, n, blocks - 1, n);
        for (int i = 1; i < blocks; i++) now[i] = 4e18;
    }
    std::cout << now[n] << "\n";
}
