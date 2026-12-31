#include <iostream>

void move(int disks, int from, int to) {
    if (disks == 0) return;
    int spare = 6 - from - to;
    move(disks - 1, from, spare);
    std::cout << from << " " << to << "\n";
    move(disks - 1, spare, to);
}

int main() {
    int n;
    std::cin >> n;
    std::cout << (1 << n) - 1 << "\n";
    move(n, 1, 3);
}
