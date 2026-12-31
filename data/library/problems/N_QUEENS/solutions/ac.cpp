#include <iostream>
#include <vector>

int n;
std::vector<bool> column(10), up(20), down(20);

int place(int row) {
    if (row == n) return 1;
    int ways = 0;
    for (int c = 0; c < n; c++) {
        if (column[c] || up[row + c] || down[row - c + n]) continue;
        column[c] = up[row + c] = down[row - c + n] = true;
        ways += place(row + 1);
        column[c] = up[row + c] = down[row - c + n] = false;
    }
    return ways;
}

int main() {
    std::cin >> n;
    std::cout << place(0) << "\n";
}
