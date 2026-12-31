#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    int n;
    std::cin >> n;
    std::vector<std::vector<int>> time(n, std::vector<int>(n));
    for (auto &row : time)
        for (int &x : row) std::cin >> x;
    std::vector<int> job(n);
    std::iota(job.begin(), job.end(), 0);
    int best = 1000000;
    do {
        int total = 0;
        for (int i = 0; i < n; i++) total += time[i][job[i]];
        best = std::min(best, total);
    } while (std::next_permutation(job.begin(), job.end()));
    std::cout << best << "\n";
}
