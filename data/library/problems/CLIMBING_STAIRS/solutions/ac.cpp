#include <iostream>

int main() {
    int n;
    std::cin >> n;
    int before = 1, ways = 1;
    for (int i = 2; i <= n; i++) {
        int next = (before + ways) % 1000000007;
        before = ways;
        ways = next;
    }
    std::cout << ways << "\n";
}
