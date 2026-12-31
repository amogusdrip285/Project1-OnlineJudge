#include <iostream>
#include <string>
#include <vector>

int main() {
    int n, m;
    std::cin >> n >> m;
    std::vector<int> ways(m);
    ways[0] = 1;
    for (int i = 0; i < n; i++) {
        std::string row;
        std::cin >> row;
        for (int j = 0; j < m; j++) {
            if (row[j] == '*') ways[j] = 0;
            else if (j > 0) ways[j] = (ways[j] + ways[j - 1]) % 1000000007;
        }
    }
    std::cout << ways[m - 1] << "\n";
}
